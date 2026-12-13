# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle Oic. Protocols package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle_oic._protocols.base import FlextTapOracleOicProtocolsBase
    from flext_tap_oracle_oic._protocols.envelope import (
        FlextTapOracleOicProtocolsEnvelope,
    )
    from flext_tap_oracle_oic._protocols.streams import (
        FlextTapOracleOicProtocolsStreams,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapOracleOicProtocolsBase": ".base",
    "FlextTapOracleOicProtocolsEnvelope": ".envelope",
    "FlextTapOracleOicProtocolsStreams": ".streams",
}
__all__ = (
    "FlextTapOracleOicProtocolsBase",
    "FlextTapOracleOicProtocolsEnvelope",
    "FlextTapOracleOicProtocolsStreams",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
