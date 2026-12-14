"""Observable behavior of the public Oracle OIC tap facade.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import flext_infra

from tests import (
    FlextTapOracleOic,
    FlextTapOracleOicPaginator,
    FlextTapOracleOicSettings,
    c,
    m,
    p,
    t,
    tm,
    u,
)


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
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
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
        with flext_infra.FlextInfraTestRunner.nodes.raises(
            c.ValidationError,
            match=r"TapOracleOic\.include_infrastructure",
        ):
            FlextTapOracleOic(
                settings={"include_infrastructure": "false"},
                validate_config=False,
            )

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        "envelope_key", ["items", "data"]
    )
    def test_paginator_returns_raw_tokens_and_stops_on_empty_pages(
        envelope_key: str,
    ) -> None:
        """Singer consumes a token or None, never a result wrapper."""
        paginator = FlextTapOracleOicPaginator()
        records: list[t.JsonValue] = [
            {"id": str(index)}
            for index in range(c.TapOracleOic.DEFAULT_PAGINATOR_PAGE_SIZE)
        ]
        body: t.JsonDict = {envelope_key: records}
        response = m.Api.HttpResponse(
            status_code=200,
            request_id="paginator-page-1",
            body=body,
        )

        tm.that(
            paginator.fetch_next(response),
            eq=paginator.current_value + len(records),
        )
        empty_response = m.Api.HttpResponse(
            status_code=200,
            request_id="paginator-page-empty",
            body={envelope_key: []},
        )

        def exhausted(value: object) -> bool:
            return value is None

        tm.that(paginator.fetch_next(empty_response), where=exhausted)

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        "envelope_key", ["items", "data"]
    )
    def test_paginator_rejects_malformed_pages(envelope_key: str) -> None:
        """Malformed collection payloads cannot signal successful exhaustion."""
        response = m.Api.HttpResponse(
            status_code=200,
            request_id="paginator-page-malformed",
            body={envelope_key: "not-a-collection"},
        )

        with flext_infra.FlextInfraTestRunner.nodes.raises(c.ValidationError):
            FlextTapOracleOicPaginator().fetch_next(response)
