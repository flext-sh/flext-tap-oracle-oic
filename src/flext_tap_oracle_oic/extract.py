"""Oracle OIC record fetcher for the declarative Singer tap.

The tap exposes the Singer CLI through ``FlextMeltanoDeclarativeTap``; this
service owns the consumer-side record retrieval that the declarative runtime
delegates to a ``p.Meltano.RecordFetcher``.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from flext_tap_oracle_oic import (
    FlextTapOracleOic,
    FlextTapOracleOicPaginator,
    c,
    m,
    p,
    r,
    t,
)


class FlextTapOracleOicExtractService:
    """Fetch one OIC stream's records through the authenticated API client."""

    @staticmethod
    def fetch(
        request: p.Meltano.FetchRequest,
    ) -> p.Result[p.Meltano.FetchResult]:
        """Fetch the records of ``request.stream_name`` by paginating OIC.

        The service has no filter by date, so the read ends early only when a
        page proves that every later record precedes ``request.start_value``.

        Args:
            request: Fetch request naming the stream and carrying the flat
                Singer configuration parsed by the declarative tap CLI.

        Returns:
            Result succeeding with the stream records, or failing with the
            first authentication, transport, or response failure.

        """
        tap = FlextTapOracleOic(settings=request.config, validate_config=False)
        stream = next(
            (
                candidate
                for candidate in tap.discover_oic_streams()
                if candidate.name == request.stream_name
            ),
            None,
        )
        if stream is None:
            return r[p.Meltano.FetchResult].fail(
                f"Unknown stream: {request.stream_name}",
            )
        paginator = FlextTapOracleOicPaginator(
            page_size=c.TapOracleOic.DEFAULT_PAGE_SIZE,
        )
        records: list[t.JsonMapping] = []
        while True:
            response = tap.client.get(
                f"{stream.path}?limit={paginator.page_size}"
                f"&offset={paginator.current_value}",
            )
            if response.failure:
                return r[p.Meltano.FetchResult].from_failure(response)
            page = paginator.items(response.value)
            records.extend(page)
            next_offset = paginator.fetch_next(response.value)
            if next_offset is None or (
                stream.updated_order
                and FlextTapOracleOicExtractService._ends_before(
                    [item.get(str(stream.replication_key)) for item in page],
                    request.start_value,
                )
            ):
                return r[p.Meltano.FetchResult].ok(
                    m.Meltano.FetchResult(records=tuple(records)),
                )
            paginator.current_value = next_offset

    @staticmethod
    def _ends_before(updates: Sequence[t.JsonValue], start: t.JsonValue | None) -> bool:
        """Tell whether a page listed by update time is newest first and ends early.

        The service does not document the direction of the list, so only the page
        proves it. An update without a readable date proves nothing.

        Returns:
            True only when every later record surely precedes ``start``.

        """
        try:
            times = [datetime.fromisoformat(str(value)) for value in updates]
            return (
                times[0] > times[-1]
                and times == sorted(times, reverse=True)
                and times[-1] < datetime.fromisoformat(str(start))
            )
        except c.EXC_TYPE_VALIDATION:
            return False


__all__: list[str] = ["FlextTapOracleOicExtractService"]
