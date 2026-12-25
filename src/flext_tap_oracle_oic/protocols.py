# AUTO-GENERATED FILE — Regenerate with: make check
"""Singer Oracle OIC tap protocols for FLEXT ecosystem.

Composes the Meltano and OIC contracts with the stream models of the tap.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from flext_meltano import FlextMeltanoProtocols
from flext_oracle_oic import FlextOracleOicProtocols

from flext_tap_oracle_oic._protocols import (
    FlextTapOracleOicProtocolsBase,
    FlextTapOracleOicProtocolsEnvelope,
    FlextTapOracleOicProtocolsStreams,
)


class FlextTapOracleOicProtocols(
    FlextMeltanoProtocols,
    FlextOracleOicProtocols,
):
    """Singer Oracle OIC tap protocols facade — composes Meltano + OracleOic."""

    class TapOracleOic(
        FlextTapOracleOicProtocolsBase,
        FlextTapOracleOicProtocolsEnvelope,
        FlextTapOracleOicProtocolsStreams,
    ):
        """Singer Tap Oracle OIC structural protocols (consumer surface)."""


p = FlextTapOracleOicProtocols
__all__: list[str] = ["FlextTapOracleOicProtocols", "p"]
