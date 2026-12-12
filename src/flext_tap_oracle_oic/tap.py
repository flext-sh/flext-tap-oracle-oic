"""Oracle Integration Cloud tap implementation.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import MutableMapping, Sequence
from typing import ClassVar, override

from flext_meltano import FlextMeltanoAbstractions

from flext_tap_oracle_oic import (
    FlextTapOracleOicAuthenticator,
    FlextTapOracleOicClient,
    FlextTapOracleOicSettings,
    c,
    m,
    p,
    r,
    t,
    u,
)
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
            "oic_url": {"type": "string", "description": "OIC instance URL"},
            "oauth_scope": {"type": ["string", "null"], "description": "OAuth2 scope"},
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
        self._client: FlextTapOracleOicClient | None = None

    @property
    def oic_settings(self) -> FlextTapOracleOicSettings:
        """The typed OIC settings."""
        return self._oic_settings

    @property
    def client(self) -> FlextTapOracleOicClient:
        """The Oracle OIC API client, constructing it on first access."""
        if self._client is None:
            config_dict = self._tap_config
            oic_config_data: t.JsonMapping = {
                "oauth_client_id": str(config_dict["oauth_client_id"]),
                "oauth_client_secret": str(config_dict["oauth_client_secret"]),
                "oauth_token_url": str(config_dict["oauth_token_url"]),
                "oauth_audience": str(
                    config_dict.get("oauth_scope", "urn:opc:resource:consumer:all"),
                ),
                "base_url": str(config_dict["oic_url"]),
                "timeout": u.to_positive_int(
                    config_dict.get("request_timeout"),
                    default=30,
                ),
                "max_retries": u.to_positive_int(
                    config_dict.get("max_retries"),
                    default=3,
                ),
            }
            oic_config = FlextTapOracleOicSettings.model_validate({
                "TapOracleOic": oic_config_data,
            })
            authenticator = FlextTapOracleOicAuthenticator(settings=oic_config)
            self._client = FlextTapOracleOicClient(
                settings=oic_config,
                authenticator=authenticator,
            )
        return self._client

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
        catalog_entries: list[p.Meltano.SingerCatalogEntry] = []
        for stream in streams:
            entry_result = u.Meltano.build_catalog_entry(
                stream_name=stream.name,
                schema=stream.stream_schema,
                key_properties=(),
                replication_key=stream.replication_key,
            )
            if entry_result.failure:
                return r[t.JsonMapping].from_failure(entry_result)
            catalog_entries.append(entry_result.value)
        catalog: t.JsonMapping = u.json_mapping_adapter().validate_python(
            m.Meltano.SingerCatalog(
                streams=tuple(
                    m.Meltano.SingerCatalogEntry.model_validate(
                        entry, from_attributes=True
                    )
                    for entry in catalog_entries
                )
            ).model_dump(
                by_alias=True,
                exclude_defaults=True,
                exclude_none=True,
                mode="json",
            ),
        )
        return r[t.JsonMapping].ok(
            u.json_mapping_adapter().validate_python({
                "streams": catalog.get("streams", []),
            }),
        )

    def test_connection(self) -> p.Result[bool]:
        """Test the connection to Oracle OIC with a real API request.

        Returns:
            Result succeeding with ``True`` when the API responds
            successfully, or failing with the connection error.


        """

        def _run_test_connection() -> p.Result[bool]:
            self.logger.info("Testing Oracle OIC connection")
            test_result = self.client.get("integrations")
            if test_result.success:
                self.logger.info("Oracle OIC connection test successful")
                return r[bool].ok(value=True)
            error_msg = f"Oracle OIC connection test failed: {test_result.error}"
            self.logger.error(error_msg)
            return r[bool].fail(error_msg)

        try:
            return _run_test_connection()
        except c.Meltano.SINGER_SAFE_EXCEPTIONS as e:
            exception_msg = f"Oracle OIC connection test exception: {e}"
            self.logger.exception(exception_msg)
            return r[bool].fail(exception_msg)


__all__: list[str] = ["FlextTapOracleOic"]
