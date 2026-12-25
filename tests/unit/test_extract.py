"""Extraction through the real Singer command and a real HTTP peer.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import contextlib
import io
from datetime import UTC, datetime, timedelta
from secrets import token_urlsafe
from typing import TYPE_CHECKING

from flext_infra import FlextInfraTestRunner

from tests import FlextTapOracleOic, FlextTapOracleOicCli, c, t, tm, u

if TYPE_CHECKING:
    from pathlib import Path


class TestsFlextTapOracleOicExtract:
    """The tap reads from the saved position and never loses a record."""

    PAGE = c.TapOracleOic.DEFAULT_PAGE_SIZE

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
        tmp_path: Path,
        items: list[t.JsonDict],
        stream: str,
        saved: str | None,
        instance: str | None = None,
    ) -> tuple[int, int, list[int]]:
        """Run the console command over one stream.

        Returns:
            The exit status, the records sent and the offsets read at the
            documented address for ``instance``.

        """
        seen: list[tuple[str, str | None, int]] = []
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
        with u.Tests.oic_server(stream, items, seen) as url:
            config_path.write_text(
                tm.ok(
                    u.Cli.json_dumps({
                        "oauth_client_id": "client",
                        "oauth_client_secret": token_urlsafe(),
                        "oauth_token_url": f"{url}/token",
                        "oic_url": url,
                        "integration_instance": instance,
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
                for path, named, offset in seen
                if path == f"{c.TapOracleOic.OIC_API_BASE_PATH}/{stream}"
                and named == instance
            ],
        )

    def test_first_run_reads_every_page(self, tmp_path: Path) -> None:
        """Without a saved position the documented configuration loads all."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        status, sent, offsets = self._sync(tmp_path, items, "integrations", None)
        tm.that(status, eq=0)
        tm.that(sent, eq=len(items))
        tm.that(offsets, eq=[0, self.PAGE, 2 * self.PAGE, 3 * self.PAGE])

    def test_design_time_address_names_the_service_instance(
        self, tmp_path: Path
    ) -> None:
        """Every page names the instance a shared design-time host serves."""
        items = self._items(range(self.PAGE, -1, -1))
        status, sent, offsets = self._sync(
            tmp_path, items, "integrations", None, "service-instance"
        )
        tm.that(status, eq=0)
        tm.that(sent, eq=len(items))
        tm.that(offsets, eq=[0, self.PAGE])

    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("stream", "newest_first", "pages"),
        [
            ("integrations", True, 1),
            ("integrations", False, 4),
            ("libraries", True, 4),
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

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("lifetime", "reused"),
        [(3600, True), (c.TapOracleOic.MIN_TOKEN_EXPIRY_BUFFER, False), (None, False)],
    )
    def test_token_serves_until_it_is_about_to_expire(
        lifetime: int | None, *, reused: bool
    ) -> None:
        """A token is asked for again only when its stated life ends or is unknown."""
        with u.Tests.oic_server("integrations", (), [], lifetime) as url:
            authenticator = FlextTapOracleOic(
                settings={"oauth_token_url": f"{url}/token"}
            ).client.authenticator
            first = tm.ok(authenticator.fetch_access_token())
            second = tm.ok(authenticator.fetch_access_token())
        tm.that(first == second, eq=reused)

    def test_item_without_a_date_keeps_the_read_going(self, tmp_path: Path) -> None:
        """An item whose order is unknown is no proof, and it is sent."""
        items = self._items(range(3 * self.PAGE - 1, -1, -1))
        items[1] = {"id": "undated", "name": "undated", "lastUpdated": None}
        saved = str(items[3]["lastUpdated"])
        status, sent, offsets = self._sync(tmp_path, items, "integrations", saved)
        tm.that(status, eq=0)
        tm.that(sent, eq=4)
        tm.that(offsets, eq=[0, self.PAGE])
