"""Scalar constants for flext-tap-oracle-oic.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from flext_tap_oracle_oic import t


class FlextTapOracleOicConstantsValues:
    """Scalar constants mixed into the ``c.TapOracleOic`` namespace tree.

    Inherited attributes do not appear in the namespace class's ``vars()``,
    so the runtime census stops flagging them while every consumer path
    keeps resolving.

    """

    class TapOracleOic:
        """Tap Oracle OIC scalar constants."""

        # === Regex authority for the TapOracleOic domain ===
        OCI_REGION_RE: t.RegexPattern = re.compile(r"(\w+-\w+-\d+)")

        CORE_STREAMS: tuple[str, ...] = (
            "integrations",
            "connections",
            "packages",
            "lookups",
            "libraries",
        )
        INFRASTRUCTURE_STREAMS: tuple[str, ...] = ("certificates", "adapters")


__all__: list[str] = ["FlextTapOracleOicConstantsValues"]
