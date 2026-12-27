"""Observable behavior of the public Oracle OIC tap facade.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from flext_infra import FlextInfraTestRunner

from tests import FlextTapOracleOic, FlextTapOracleOicSettings, c, p, tm, u


class TestsFlextTapOracleOic:
    """Public tap construction and Singer discovery contracts."""

    @staticmethod
    def test_default_tap_exposes_typed_public_settings(
        tap_oracle_oic: FlextTapOracleOic,
        tap_instance: p.Meltano.TapInstance,
    ) -> None:
        """The public facade exposes typed settings and its request identity."""
        tm.that(tap_oracle_oic.oic_settings, is_=FlextTapOracleOicSettings)
        tm.that(tap_instance.tap_type, eq=tap_oracle_oic.name)

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("include_infrastructure", "expected_infrastructure"),
        [(False, False), (True, True), (None, None)],
    )
    def test_discovery_returns_the_canonical_public_stream_catalog(
        tap_instance: p.Meltano.TapInstance,
        *,
        include_infrastructure: bool | None,
        expected_infrastructure: bool | None,
    ) -> None:
        """Discovery returns exactly the streams owned by the public constants."""
        tap_oracle_oic = FlextTapOracleOic(
            settings={"include_infrastructure": include_infrastructure},
            validate_config=False,
        )
        names = u.Tests.discover_stream_names(tap_oracle_oic, tap_instance)
        validated_infrastructure = (
            tap_oracle_oic.oic_settings.TapOracleOic.include_infrastructure
        )
        tm.that(validated_infrastructure, eq=expected_infrastructure)
        expected_names = tuple(c.TapOracleOic.CORE_STREAMS)
        if validated_infrastructure:
            expected_names += tuple(c.TapOracleOic.INFRASTRUCTURE_STREAMS)

        tm.that(names, eq=expected_names)

    @staticmethod
    def test_public_settings_reject_string_infrastructure_flag() -> None:
        """The strict namespace rejects strings even in the public relaxed mode."""
        with FlextInfraTestRunner.nodes.raises(
            c.ValidationError,
            match=r"TapOracleOic\.include_infrastructure",
        ):
            FlextTapOracleOic(
                settings={"include_infrastructure": "false"},
                validate_config=False,
            )
