"""Module skeleton for TestsFlextTapOracleOicUtilities.

Test utilities for flext-tap-oracle-oic.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Generator, Mapping, Sequence
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from secrets import token_urlsafe
from threading import Thread
from typing import TYPE_CHECKING
from urllib.parse import parse_qs, urlsplit

from flext_tests import FlextTestsUtilities

from tests import FlextTapOracleOicUtilities, p, t, tm

if TYPE_CHECKING:
    from tests import FlextTapOracleOic


class TestsFlextTapOracleOicUtilities(FlextTestsUtilities, FlextTapOracleOicUtilities):
    """Test utilities for flext-tap-oracle-oic."""

    class Tests(FlextTestsUtilities.Tests):
        """Typed helpers for public tap behavior."""

        @staticmethod
        @contextmanager
        def oic_server(
            items: Sequence[t.JsonDict],
            seen: list[tuple[str, int]],
            granted: list[tuple[str, t.JsonDict]] | None = None,
            silent_from: int | None = None,
        ) -> Generator[str]:
            """Serve a token and one paged collection on a real local socket.

            Yields:
                The base URL; ``seen`` collects the path and offset of each read, and
                ``granted`` the client and the form of each token request. From the
                offset ``silent_from`` on, the answer is an empty 204.

            """

            class Handler(BaseHTTPRequestHandler):
                """Bounded peer that speaks the token and collection contracts."""

                def do_POST(self) -> None:
                    """Grant a token to any client."""
                    body = self.rfile.read(int(self.headers["Content-Length"]))
                    if granted is not None:
                        form = parse_qs(body.decode(), strict_parsing=True)
                        granted.append((
                            str(self.headers["Authorization"]),
                            {key: value[0] for key, value in form.items()},
                        ))
                    self.reply({
                        "access_token": token_urlsafe(),
                        "token_type": "Bearer",
                        "expires_in": 3600,
                    })

                def do_GET(self) -> None:
                    """Return the requested page of the collection."""
                    url = urlsplit(self.path)
                    query = parse_qs(url.query)
                    offset, limit = int(query["offset"][0]), int(query["limit"][0])
                    if query.get("integrationInstance") != ["service-1"]:
                        self.send_error(400, "integrationInstance is required")
                        return
                    seen.append((url.path, offset))
                    if silent_from is not None and offset >= silent_from:
                        self.send_response(204)
                        self.end_headers()
                        return
                    self.reply({
                        "items": [*items[offset : offset + limit]],
                        "hasMore": offset + limit < len(items),
                    })

                def reply(self, payload: t.JsonDict) -> None:
                    """Write one JSON response."""
                    body = tm.ok(
                        TestsFlextTapOracleOicUtilities.Cli.json_dumps(payload)
                    ).encode()
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)

            server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                yield f"http://127.0.0.1:{server.server_port}"
            finally:
                server.shutdown()
                thread.join()
                server.server_close()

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
