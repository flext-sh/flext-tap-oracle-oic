"""Base models for flext-tap-oracle-oic private family.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Annotated, ClassVar

import flext_meltano
from flext_meltano import m, t

from flext_tap_oracle_oic._protocols import FlextTapOracleOicProtocolsBase


class FlextTapOracleOicModelsBase:
    """Base models for the flext-tap-oracle-oic _models family."""

    class ConfigNamespace(m.BaseModel):
        """Open, frozen namespace exposing every ``config/*.yaml`` domain."""

        model_config: ClassVar[t.ConfigDict] = m.ConfigDict(extra="allow", frozen=True)

    class StreamBase(m.BaseModel):
        """Base stream model for Oracle Integration Cloud APIs.

        Carries the Singer stream contract shared by every OIC stream:
        incremental replication identity, the JSON schema mapping, and the
        audit-trail properties spread into each concrete stream schema.

        """

        model_config: ClassVar[t.ConfigDict] = m.ConfigDict(
            arbitrary_types_allowed=True, extra="forbid"
        )

        settings: Annotated[
            t.JsonMapping,
            m.Field(
                description="Runtime stream settings passed by the tap",
            ),
        ] = m.Field(
            default_factory=dict,
            validate_default=True,
        )
        name: Annotated[
            str,
            m.Field(description="Canonical Singer stream name"),
        ] = ""
        path: Annotated[
            str,
            m.Field(description="OIC API resource path for the stream"),
        ] = ""
        replication_key: Annotated[
            str | None,
            m.Field(description="Incremental replication key field"),
        ] = None
        stream_schema: Annotated[
            t.JsonMapping,
            m.Field(
                description="Singer JSON schema mapping for the stream",
            ),
        ] = m.Field(
            default_factory=dict,
            validate_default=True,
        )
        requires_design_api: ClassVar[bool] = False
        requires_runtime_api: ClassVar[bool] = False
        api_path: ClassVar[str | None] = None
        api_category: ClassVar[str] = "core"
        default_sort: ClassVar[str | None] = None
        primary_keys: ClassVar[Sequence[str]] = []

        @staticmethod
        def oic_common_properties() -> tuple[
            FlextTapOracleOicProtocolsBase.SingerProperty, ...
        ]:
            """Build the shared audit properties when a stream needs its schema.

            Returns:
                The creation and modification fields for this schema.

            """
            return (
                flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                    "created",
                    flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                    description="Creation timestamp",
                ),
                flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                    "lastUpdated",
                    flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                    description="Last update timestamp",
                ),
                flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                    "createdBy",
                    flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                    description="Created by user",
                ),
                flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                    "lastUpdatedBy",
                    flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                    description="Last updated by user",
                ),
            )

        @staticmethod
        def schema_mapping(
            properties: FlextTapOracleOicProtocolsBase.SchemaSource,
        ) -> t.JsonMapping:
            """Dump one Singer property list into the typed stream schema contract.

            Args:
                properties: The constructed Singer SDK property list to dump.

            Returns:
                The stream schema mapping produced by the property list.

            """
            return properties.to_dict()


__all__: list[str] = ["FlextTapOracleOicModelsBase"]
