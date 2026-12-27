"""Oracle Integration Cloud tap implementation.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import MutableMapping, Sequence
from typing import ClassVar, override

from flext_meltano import FlextMeltanoAbstractions
from flext_oracle_oic import FlextOracleOicClient

from flext_tap_oracle_oic import FlextTapOracleOicSettings, c, m, p, r, t, u
from flext_tap_oracle_oic._models import (
    FlextTapOracleOicModelsBase,
    FlextTapOracleOicModelsStreams,
)


class FlextTapOracleOic(FlextMeltanoAbstractions):
    """Oracle Integration Cloud tap implementation using flext-oracle-oic."""

    name: ClassVar[str] = "tap-oracle-oic"
    capabilities: ClassVar[Sequence[str]] = ["catalog", "state", "discover"]
    config_jsonschema: ClassVar[t.JsonMapping] = {
        "type": "object",
        "properties": {
            "oauth_client_id": {"type": "string", "description": "OAuth2 client ID"},
            "oauth_client_secret": {
                "type": "string",
                "description": "OAuth2 client secret",
                # Singer JSON-schema secret marker, not a credential;
                # operator-authorized false positive 2026-09-23 (bead flext-tdtyq).
                "secret": True,  # nosec B105
            },
            "oauth_token_url": {"type": "string", "description": "OAuth2 token URL"},
            "oic_url": {
                "type": "string",
                "description": "OIC host URL, without the API path",
            },
            "oauth_scope": {
                "type": ["string", "null"],
                "description": "OAuth2 scope, when no audience is given",
            },
            "oauth_audience": {
                "type": ["string", "null"],
                "description": "Audience of the instance, such as https://host",
            },
            "integration_instance": {
                "type": ["string", "null"],
                "description": "Service instance name; required by a design-time URL",
            },
            "request_timeout": {
                "type": "integer",
                "description": "Request timeout in seconds",
            },
            "page_size": {
                "type": "integer",
                "description": "Records per page",
            },
            "include_infrastructure": {
                "type": ["boolean", "null"],
                "description": "Include infrastructure streams",
            },
        },
        "required": [
            "oauth_client_id",
            "oauth_client_secret",
            "oauth_token_url",
            "oic_url",
        ],
    }

    def __init__(
        self,
        *,
        settings: t.JsonMapping | None = None,
        validate_config: bool = True,
    ) -> None:
        """Initialize Oracle OIC tap with library composition.

        Args:
            settings: Flat Singer tap configuration mapping; maps into the
                namespaced settings SSOT (``settings.TapOracleOic.*``).
            validate_config: Validate the composed settings strictly when
                true.


        """
        super().__init__()
        self._tap_config = u.json_dict_adapter().validate_python(settings or {})
        # NOTE (multi-agent): flat Singer config maps into the namespaced
        # settings SSOT (settings.TapOracleOic.*, ADR-005); unknown keys rejected.
        self._oic_settings = FlextTapOracleOicSettings.model_validate(
            {"TapOracleOic": self._tap_config},
            strict=validate_config,
        )

    @property
    def oic_settings(self) -> FlextTapOracleOicSettings:
        """The typed OIC settings."""
        return self._oic_settings

    def connect(self) -> p.Result[FlextOracleOicClient]:
        """Build the client of the OIC library from the settings of the tap.

        Returns:
            The client, or the setting that the library or the issuer refuses.

        """
        return r[FlextOracleOicClient].create_from_callable(self._build_client)

    def _build_client(self) -> FlextOracleOicClient:
        """Give the settings of the tap to the client of the OIC library.

        Returns:
            The client of the configured instance.

        """
        tap = self._oic_settings.TapOracleOic
        return FlextOracleOicClient(
            connection_config=m.OracleOic.OICConnectionConfig(
                base_url=tap.oic_url,
                integration_instance=tap.integration_instance or "",
                request_timeout=tap.request_timeout,
            ),
            auth_config=m.OracleOic.OICAuthConfig(
                oauth_client_id=tap.oauth_client_id,
                oauth_client_secret=t.SecretStr(tap.oauth_client_secret),
                oauth_token_url=tap.oauth_token_url,
                oauth_client_aud=tap.oauth_audience,
                oauth_scope=tap.oauth_scope or "",
            ),
        )

    def discover_oic_streams(
        self,
    ) -> Sequence[FlextTapOracleOicModelsBase.StreamBase]:
        """Discover OIC stream class instances for this tap.

        Returns:
            Sequence of configured stream model instances, one per declared
            stream name (infrastructure streams included only when enabled).


        """
        self.logger.info("Discovering Oracle OIC streams using consolidated streams")
        stream_names = list(c.TapOracleOic.CORE_STREAMS)
        if self._oic_settings.TapOracleOic.include_infrastructure:
            stream_names.extend(c.TapOracleOic.INFRASTRUCTURE_STREAMS)
        # The registry derives from the declaring namespace: every stream class
        # owns its ``name`` default, so no hand-maintained name→class table exists.
        registry: MutableMapping[str, type[FlextTapOracleOicModelsBase.StreamBase]] = {}
        for member_name in tuple(vars(FlextTapOracleOicModelsStreams)):
            member = getattr(FlextTapOracleOicModelsStreams, member_name)
            if not isinstance(member, type) or not issubclass(
                member,
                FlextTapOracleOicModelsBase.StreamBase,
            ):
                continue
            registry[str(member.model_fields["name"].default)] = member
        streams = [
            registry[stream_name].model_validate({"settings": self._tap_config})
            for stream_name in stream_names
        ]
        self.logger.info("Discovered %s streams from Oracle OIC", len(streams))
        return streams

    @override
    def discover_streams(
        self,
        tap_instance: p.Meltano.TapInstance,
    ) -> p.Result[t.JsonMapping]:
        """Discover the stream catalog matching the base-class contract.

        Args:
            tap_instance: Unused; accepted for the base-class signature.

        Returns:
            Result succeeding with the Singer catalog mapping, or failing
            when a catalog entry cannot be built.


        """
        _ = tap_instance
        streams = self.discover_oic_streams()
        stream_defs: t.JsonValueList = []
        for stream in streams:
            entry_result = u.Meltano.build_catalog_entry(
                stream_name=stream.name,
                schema=stream.stream_schema,
                key_properties=(),
                replication_key=stream.replication_key,
            )
            if entry_result.failure:
                return r[t.JsonMapping].from_failure(entry_result)
            stream_defs.append(
                entry_result.value.model_dump(
                    by_alias=True,
                    exclude_defaults=True,
                    exclude_none=True,
                    mode="json",
                ),
            )
        payload: t.JsonDict = {c.Meltano.PayloadKey.STREAMS: stream_defs}
        return r[t.JsonMapping].ok(payload)

    def test_connection(self) -> p.Result[bool]:
        """Test the connection to Oracle OIC with a real API request.

        Returns:
            Result succeeding with ``True`` when the API responds
            successfully, or failing with the connection error.


        """
        self.logger.info("Testing Oracle OIC connection")
        return self.connect().flat_map(
            lambda client: next(client.read_pages("/integrations", page_size=1)).map(
                lambda _page: True
            )
        )


__all__: list[str] = ["FlextTapOracleOic"]
