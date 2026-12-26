"""Singer Oracle OIC tap protocol contracts.

Structural contracts of the Singer SDK helpers and of the stream models. The
contracts of the service itself belong to ``flext-oracle-oic``.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from flext_meltano import FlextMeltanoProtocols, t


class FlextTapOracleOicProtocolsBase:
    """Singer Tap Oracle OIC structural protocol contracts for ``p.TapOracleOic``."""

    @runtime_checkable
    class SingerProperty(Protocol):
        """Structural contract for one upstream Singer SDK property helper.

        ``singer_sdk`` exposes the property class through a class-body alias
        that the static checkers reject in type position; this pins the
        runtime shape (a named property helper) at the single declaration
        site instead of leaking the partially-unknown member type.

        """

        name: str

    @runtime_checkable
    class SchemaSource(Protocol):
        """Structural contract for Singer SDK schema carriers dumped to JSON."""

        def to_dict(self) -> t.JsonMapping:
            """Dump the carrier to a JSON Schema mapping."""
            ...

    @runtime_checkable
    class ConfigNamespace(FlextMeltanoProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

    @runtime_checkable
    class StreamBase(FlextMeltanoProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        settings: t.JsonMapping
        name: str
        path: str
        replication_key: str | None
        stream_schema: t.JsonMapping


__all__: list[str] = ["FlextTapOracleOicProtocolsBase"]
