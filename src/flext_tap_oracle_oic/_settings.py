"""FLEXT Tap Oracle OIC settings — namespaced under ``settings.TapOracleOic``.

Universal fields via MRO; project fields in the ``TapOracleOic`` group with
simple scalar types (env-settable). URL/header/token construction lives in
consumers (tap.py), not in settings.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import TYPE_CHECKING, Annotated, ClassVar

from flext_core import FlextSettings, FlextSettingsConfig, m, t

_DEFAULT_BASE_URL = "https://localhost.integration.ocp.oraclecloud.com"


class FlextTapOracleOicSettings(FlextSettings):
    """Oracle OIC Singer tap settings; fields under ``settings.TapOracleOic.*``."""

    model_config: ClassVar[t.SettingsConfigDict] = (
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
        oauth_scope: Annotated[
            str | None,
            m.Field(description="OAuth scope; the scope of all resources when absent"),
        ] = None
        oauth_audience: Annotated[
            str | None,
            m.Field(
                description="Instance audience; composes the two documented scopes"
            ),
        ] = None
        oic_url: Annotated[str, m.Field(description="OIC host URL")] = _DEFAULT_BASE_URL
        integration_instance: Annotated[
            str | None,
            m.Field(description="Service instance name; required by a design-time URL"),
        ] = None
        request_timeout: Annotated[int, m.Field(ge=1, description="Timeout (s)")] = 30
        page_size: Annotated[int, m.Field(ge=1, description="Records per page")] = 50
        include_infrastructure: Annotated[
            bool | None, m.Field(description="Infrastructure streams")
        ] = False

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
