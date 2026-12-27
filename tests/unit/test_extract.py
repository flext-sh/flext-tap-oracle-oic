"""Extraction through the real Singer command and a real HTTP peer.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import base64
import contextlib
import io
from datetime import UTC, datetime, timedelta
from secrets import token_urlsafe
from typing import TYPE_CHECKING

from flext_infra import FlextInfraTestRunner

from tests import (
    FlextTapOracleOic,
    FlextTapOracleOicCli,
    FlextTapOracleOicExtractService,
    m,
    t,
    tm,
    u,
)

if TYPE_CHECKING:
    from pathlib import Path


class TestsFlextTapOracleOicExtract:
    """The tap reads from the saved position and never loses a record."""

    PAGE = 50

    @classmethod
    def _items(cls, days: range) -> list[t.JsonDict]:
        """Build three pages of items, one update per day.

        Returns:
            The items in the order of ``days``.

        """
        first = datetime(2026, 1, 1, tzinfo=UTC)
        return [
            {
                "id": f"I{day}",
                "name": f"I{day}",
                "lastUpdated": f"{first + timedelta(days=day):%Y-%m-%dT%H:%M:%S.000%z}",
            }
            for day in days
        ]

    @staticmethod
    def _sync(
        tmp_path: Path, items: list[t.JsonDict], stream: str, saved: str | None
    ) -> tuple[int, int, list[int]]:
        """Run the console command over one stream.

        Returns:
            The exit status, the records sent and the offsets read.

        """
        seen: list[tuple[str, int]] = []
        config_path, state_path = tmp_path / "config.json", tmp_path / "state.json"
        bookmark: t.JsonDict = (
            {"replication_key": "lastUpdated", "replication_key_value": saved}
            if saved
            else {}
        )
        state_path.write_text(
            tm.ok(u.Cli.json_dumps({"bookmarks": {stream: bookmark}})), "utf-8"
        )
        output = io.StringIO()
        with u.Tests.oic_server(items, seen) as url:
            config_path.write_text(
                tm.ok(
                    u.Cli.json_dumps({
                        "oauth_client_id": "client",
                        "oauth_client_secret": token_urlsafe(),
                        "oauth_token_url": f"{url}/token",
                        "oic_url": url,
                        "integration_instance": "service-1",
                    })
                ),
                "utf-8",
            )
            with contextlib.redirect_stdout(output):
                status = FlextTapOracleOicCli.run([
                    "--config",
                    str(config_path),
                    "--state",
                    str(state_path),
                ])
        messages = [
            u.json_dict_adapter().validate_json(line)
            for line in output.getvalue().splitlines()
        ]
        return (
            status,
            sum(
                message["type"] == "RECORD" and message["stream"] == stream
                for message in messages
            ),
            [
                offset
                for path, offset in seen
                if path == f"/ic/api/integration/v1/{stream}"
            ],
        )

    def test_first_run_reads_every_page(self, tmp_path: Path) -> None:
        """Without a saved position the documented configuration loads all."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        status, sent, offsets = self._sync(tmp_path, items, "integrations", None)
        tm.that(status, eq=0)
        tm.that(sent, eq=len(items))
        tm.that(offsets, eq=[0, self.PAGE, 2 * self.PAGE])

    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("stream", "newest_first", "pages"),
        [
            ("integrations", True, 1),
            ("integrations", False, 3),
            ("packages", True, 1),
            ("libraries", True, 3),
        ],
    )
    def test_saved_position_ends_the_read_only_on_proof(
        self, tmp_path: Path, stream: str, pages: int, *, newest_first: bool
    ) -> None:
        """Pages stop only when a time-ordered one shows newest first."""
        days = range(3 * self.PAGE)
        items = self._items(days[::-1] if newest_first else days)
        saved = self._items(days[-4:])[0]["lastUpdated"]
        status, sent, offsets = self._sync(tmp_path, items, stream, str(saved))
        tm.that(status, eq=0)
        tm.that(sent, eq=4)
        tm.that(offsets, eq=[page * self.PAGE for page in range(pages)])

    def test_item_without_a_date_keeps_the_read_going(self, tmp_path: Path) -> None:
        """An item whose order is unknown is no proof, and it is sent."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        items[1] = {"id": "undated", "name": "undated", "lastUpdated": None}
        saved = str(items[3]["lastUpdated"])
        status, sent, offsets = self._sync(tmp_path, items, "integrations", saved)
        tm.that(status, eq=0)
        tm.that(sent, eq=4)
        tm.that(offsets, eq=[0, self.PAGE])

    def test_a_page_out_of_order_keeps_the_read_going(self, tmp_path: Path) -> None:
        """First newer than last is no proof while the middle is not in order."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        items[1], items[2] = items[2], items[1]
        status, sent, offsets = self._sync(
            tmp_path, items, "integrations", str(items[4]["lastUpdated"])
        )
        tm.that((status, sent, offsets), eq=(0, 5, [0, self.PAGE]))

    def test_the_update_at_the_saved_position_is_no_proof(self, tmp_path: Path) -> None:
        """A page that ends exactly at the position may continue in the next one."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        saved = str(items[self.PAGE - 1]["lastUpdated"])
        status, sent, offsets = self._sync(tmp_path, items, "integrations", saved)
        tm.that((status, sent, offsets), eq=(0, self.PAGE, [0, self.PAGE]))

    def test_empty_collections_are_a_complete_read(self, tmp_path: Path) -> None:
        """A collection without records sends none and is no error."""
        tm.that(self._sync(tmp_path, [], "lookups", None), eq=(0, 0, [0]))

    @staticmethod
    def test_design_time_address_names_the_service_instance() -> None:
        """The configured size reaches the service; an unnamed instance is refused."""
        seen: list[tuple[str, int]] = []
        with u.Tests.oic_server([{"id": str(n)} for n in range(5)], seen) as url:
            config: t.JsonDict = {
                "oauth_client_id": "client",
                "oauth_client_secret": token_urlsafe(),
                "oauth_token_url": f"{url}/token",
                "oic_url": url,
                "page_size": 4,
                "request_timeout": 5,
            }
            named = FlextTapOracleOicExtractService.fetch(
                m.Meltano.FetchRequest(
                    stream_name="libraries",
                    config={**config, "integration_instance": "service-1"},
                )
            )
            unnamed = FlextTapOracleOicExtractService.fetch(
                m.Meltano.FetchRequest(stream_name="libraries", config=config)
            )
        tm.that(len(tm.ok(named).records), eq=5)
        tm.that([offset for _, offset in seen], eq=[0, 4])
        tm.fail(unnamed, has="400")

    @staticmethod
    def test_an_answer_without_content_while_paging_is_a_failure() -> None:
        """An empty 204 after the first page is neither an end nor an exception."""
        seen: list[tuple[str, int]] = []
        items: list[t.JsonDict] = [{"id": str(n)} for n in range(5)]
        with u.Tests.oic_server(items, seen, silent_from=4) as url:
            result = FlextTapOracleOicExtractService.fetch(
                m.Meltano.FetchRequest(
                    stream_name="libraries",
                    config={
                        "oauth_client_id": "client",
                        "oauth_client_secret": token_urlsafe(),
                        "oauth_token_url": f"{url}/token",
                        "oic_url": url,
                        "integration_instance": "service-1",
                        "page_size": 4,
                    },
                )
            )
        tm.that([offset for _, offset in seen], eq=[0, 4])
        tm.ok(result.failure)

    @staticmethod
    def test_the_command_fails_on_a_refused_configuration(tmp_path: Path) -> None:
        """An empty page size is refused before any request, with a failure code."""
        config = tmp_path / "config.json"
        config.write_text(
            tm.ok(
                u.Cli.json_dumps({
                    "oauth_client_id": "client",
                    "oauth_client_secret": token_urlsafe(),
                    "oauth_token_url": "https://issuer.example/token",
                    "oic_url": "https://oic.example",
                    "page_size": None,
                })
            ),
            "utf-8",
        )
        tm.that(FlextTapOracleOicCli.run(["--config", str(config)]), eq=1)

    @staticmethod
    def test_a_refused_setting_is_a_failure() -> None:
        """A plain-text token address outside this host never raises."""
        tap = FlextTapOracleOic(
            settings={
                "oauth_client_id": "client",
                "oauth_client_secret": token_urlsafe(),
                "oauth_token_url": "http://issuer.example/token",
                "oic_url": "https://oic.example",
            }
        )
        tm.ok(tap.test_connection().failure)

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("given", "scope"),
        [
            ({}, "urn:opc:resource:consumer::all"),
            ({"oauth_scope": "urn:custom"}, "urn:custom"),
            (
                {"oauth_audience": "https://oic.example"},
                (
                    "https://oic.example:443urn:opc:resource:consumer::all"
                    " https://oic.example:443/ic/api/"
                ),
            ),
        ],
    )
    def test_the_token_request_is_the_documented_one(
        given: t.JsonDict, scope: str
    ) -> None:
        """The issuer receives the scope and a secret with reserved characters."""
        granted: list[tuple[str, t.JsonDict]] = []
        with u.Tests.oic_server([{"id": "one"}], [], granted) as url:
            tap = FlextTapOracleOic(
                settings={
                    "oauth_client_id": "client",
                    "oauth_client_secret": "a&b%c+d=",
                    "oauth_token_url": f"{url}/token",
                    "oic_url": url,
                    "integration_instance": "service-1",
                    **given,
                }
            )
            tm.ok(tap.test_connection(), eq=True)
        client = base64.b64encode(b"client:a%26b%25c%2Bd%3D").decode()
        tm.that(
            granted,
            eq=[
                (
                    f"Basic {client}",
                    {"grant_type": "client_credentials", "scope": scope},
                )
            ],
        )
