"""FLEXT Tap Oracle OIC settings — namespaced under ``settings.TapOracleOic``.

Universal fields via MRO; project fields in the ``TapOracleOic`` group with
simple scalar types (env-settable). URL/header/token construction lives in
consumers (tap.py), not in settings.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import TYPE_CHECKING, Annotated, ClassVar

from flext_core import FlextSettings, FlextSettingsConfig, m

_DEFAULT_BASE_URL = "https://localhost.integration.ocp.oraclecloud.com"


class FlextTapOracleOicSettings(FlextSettings):
    """Oracle OIC Singer tap settings; fields under ``settings.TapOracleOic.*``."""

    model_config: ClassVar[FlextSettingsConfig.SettingsConfigDict] = (
        FlextSettingsConfig.SettingsConfigDict(
            env_prefix="FLEXT_TAP_ORACLE_OIC_",
            env_nested_delimiter="__",
            extra="ignore",
        )
    )

    class _TapOracleOic(m.StrictModel):
        """Namespaced Oracle OIC tap settings."""

        oauth_client_id: Annotated[str, m.Field(description="OAuth client id")] = ""
        oauth_client_secret: Annotated[
            str, m.Field(description="OAuth client secret")
        ] = ""
        oauth_token_url: Annotated[
            str,
            m.Field(
                description="OAuth token URL",
            ),
        ] = f"{_DEFAULT_BASE_URL}/oauth/token"
        oauth_audience: Annotated[
            str | None,
            m.Field(
                validation_alias=m.AliasChoices("oauth_audience", "oauth_scope"),
                description="OAuth audience; oauth_scope in the Singer configuration",
            ),
        ] = "urn:opc:resource:consumer:all"
        base_url: Annotated[
            str,
            m.Field(
                validation_alias=m.AliasChoices("base_url", "oic_url"),
                description="OIC host URL; oic_url in the Singer configuration",
            ),
        ] = _DEFAULT_BASE_URL
        integration_instance: Annotated[
            str | None,
            m.Field(
                description="Service instance name; required by a design-time URL",
            ),
        ] = None
        timeout: Annotated[int, m.Field(ge=1, description="HTTP timeout (s)")] = 30
        max_retries: Annotated[int, m.Field(ge=0, description="Max retries")] = 3
        page_size: Annotated[int, m.Field(ge=1, description="Page size")] = 10
        include_infrastructure: Annotated[
            bool | None, m.Field(description="Infrastructure streams")
        ] = False
        include_extended: Annotated[
            bool, m.Field(description="Extended metadata streams")
        ] = False
        include_monitoring: Annotated[
            bool, m.Field(description="Monitoring streams")
        ] = False
        include_logs: Annotated[bool, m.Field(description="Log streams")] = False
        include_artifacts: Annotated[bool, m.Field(description="Artifact streams")] = (
            False
        )

    if TYPE_CHECKING:
        TapOracleOic: _TapOracleOic
    else:
        TapOracleOic: _TapOracleOic = m.Field(
            default_factory=_TapOracleOic,
            description="Namespaced Oracle OIC tap settings.",
        )


settings: FlextTapOracleOicSettings
"""The process-wide validated settings singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapOracleOicSettings:
    """Resolve the settings singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "settings":
        return FlextTapOracleOicSettings.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapOracleOicSettings", "settings"]
