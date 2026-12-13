"""Module skeleton for TestsFlextTapOracleOicUtilities.

Test utilities for flext-tap-oracle-oic.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

from flext_tests import FlextTestsUtilities

from tests import FlextTapOracleOicUtilities, p, tm

if TYPE_CHECKING:
    from tests import FlextTapOracleOic


class TestsFlextTapOracleOicUtilities(FlextTestsUtilities, FlextTapOracleOicUtilities):
    """Test utilities for flext-tap-oracle-oic."""

    class Tests(FlextTestsUtilities.Tests):
        """Typed helpers for public tap behavior."""

        @staticmethod
        def discover_stream_names(
            tap: FlextTapOracleOic,
            tap_instance: p.Meltano.TapInstance,
        ) -> Sequence[str]:
            """Return stream identifiers from the public Singer catalog.

            Raises:
                TypeError: If public discovery catalog must expose a stream
                    sequence; or if public discovery catalog entries must be
                    mappings; or if public discovery catalog entries require
                    tap_stream_id.

            """
            result = tap.discover_streams(tap_instance=tap_instance)
            tm.ok(result)
            catalog = result.unwrap()
            streams = catalog.get("streams")
            tm.that(streams, is_=Sequence)
            if not isinstance(streams, Sequence) or isinstance(
                streams,
                (str, bytes),
            ):
                msg = "public discovery catalog must expose a stream sequence"
                raise TypeError(msg)
            names: list[str] = []
            for stream in streams:
                tm.that(stream, is_=Mapping)
                if not isinstance(stream, Mapping):
                    msg = "public discovery catalog entries must be mappings"
                    raise TypeError(msg)
                stream_id = stream.get("tap_stream_id")
                tm.that(stream_id, is_=str)
                if not isinstance(stream_id, str):
                    msg = "public discovery catalog entries require tap_stream_id"
                    raise TypeError(msg)
                tm.that(stream.get("stream"), eq=stream_id)
                tm.that(stream.get("schema"), is_=Mapping)
                tm.that(stream.get("metadata"), is_=list)
                names.append(stream_id)
            return tuple(names)


u = TestsFlextTapOracleOicUtilities
__all__: list[str] = ["TestsFlextTapOracleOicUtilities", "u"]
