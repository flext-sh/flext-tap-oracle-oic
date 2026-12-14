"""Oracle Integration Cloud - Consolidated Stream models.

Consolidated stream implementations following FLEXT namespace patterns.
All stream classes are inner classes of FlextTapOracleOicModelsStreams;
the tap derives its stream registry from this namespace.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import Sequence
from typing import ClassVar

import flext_meltano
from flext_meltano import FlextMeltanoModels, t

from flext_tap_oracle_oic._models import FlextTapOracleOicModelsBase


class FlextTapOracleOicModelsStreams:
    """Stream model definitions for Oracle Integration Cloud.

    Contains all OIC stream classes as inner classes; shared audit-trail
    properties come from
    ``FlextTapOracleOicModelsBase.StreamBase.oic_common_properties``.

    """

    class IntegrationsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Integrations Stream.

        Extracts complete integration metadata including configurations,
        endpoints, triggers, connections, and execution statistics.

        """

        name: str = "integrations"
        path: str = "/integrations"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        requires_design_api: ClassVar[bool] = True
        default_sort: ClassVar[str | None] = "lastUpdated:desc"
        default_expand: ClassVar[str] = "connections,endpoints"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration status",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "pattern",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration pattern",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "style",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration style",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connections",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Used connections",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "endpoints",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Integration endpoints",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "trackingu.Fields",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Tracking fields",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "payloadTracking",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Payload tracking enabled",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "tracing",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Tracing enabled",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "lockedBy",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Locked by user",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "lockedFlag",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is locked",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "projectId",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "folderId",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Folder ID",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class ConnectionsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Connections Stream.

        Extracts adapter connection configurations, security policies,
        and connection properties for integrations.

        """

        name: str = "connections"
        path: str = "/connections"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        requires_design_api: ClassVar[bool] = True
        default_sort: ClassVar[str | None] = "name:asc"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "adapterType",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter type",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "adapterDisplayName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter display name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "adapterVersion",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connectionUrl",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection URL",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "securityPolicy",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Security policy",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connectionProperties",
                            flext_meltano.FlextMeltanoSingerSdk.SingerObjectType(),
                            description="Connection properties",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "isValid",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Connection validity",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "lockedBy",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Locked by user",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "lockedFlag",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is locked",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class PackagesStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Packages Stream.

        Extracts integration packages for deployment and versioning,
        including package metadata and content information.

        """

        name: str = "packages"
        path: str = "/packages"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        default_sort: ClassVar[str | None] = "lastUpdated:desc"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "integrations",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Included integrations",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connections",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Included connections",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "size",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Package size",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "projectId",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project ID",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class LookupsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Lookups Stream.

        Extracts data transformation lookup tables used in mappings
        and transformations across integrations.

        """

        name: str = "lookups"
        path: str = "/lookups"
        primary_keys: ClassVar[Sequence[str]] = ["name"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup type",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "valueCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of lookup values",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "defaultValue",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Default lookup value",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "isReadOnly",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is read-only",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class LibrariesStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Libraries Stream.

        Extracts reusable libraries including JavaScript libraries,
        XSLT stylesheets, and custom functions.

        """

        name: str = "libraries"
        path: str = "/libraries"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "infrastructure"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library type",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "size",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Library size",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "functions",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Available functions",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class CertificatesStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Certificates Stream.

        Extracts security certificates used for SSL/TLS connections,
        message encryption, and digital signatures.

        """

        name: str = "certificates"
        path: str = "/certificates"
        primary_keys: ClassVar[Sequence[str]] = ["name"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "security"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate type",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate status",
                        ),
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
                            "expirationDate",
                            flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Expiration date",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "issuer",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate issuer",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "subject",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate subject",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "serialNumber",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Serial number",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "fingerprint",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate fingerprint",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class AdaptersStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Adapters Stream.

        Extracts available adapter information including versions,
        capabilities, and configuration options.

        """

        name: str = "adapters"
        path: str = "/adapters"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = None
        api_category: ClassVar[str] = "infrastructure"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "displayName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter display name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "vendor",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter vendor",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "category",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter category",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "capabilities",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Adapter capabilities",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connectionTypes",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Connection types",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "isCustom",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is custom adapter",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "isDeprecated",
                            flext_meltano.FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is deprecated",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "documentationUrl",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Documentation URL",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class ProjectsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Projects Stream.

        Extracts project organization data including folder structure,
        permissions, and resource grouping.

        """

        name: str = "projects"
        path: str = "/projects"
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "extended"
        requires_design_api: ClassVar[bool] = True
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project description",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "folders",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Project folders",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "integrationCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of integrations",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connectionCount",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of connections",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "permissions",
                            flext_meltano.FlextMeltanoSingerSdk.SingerArrayType(
                                flext_meltano.FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Project permissions",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class ExecutionsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Executions Stream.

        Extracts integration execution data including status,
        performance metrics, and error information.

        """

        name: str = "executions"
        path: str = "/monitoring/v1/integrations"
        primary_keys: ClassVar[Sequence[str]] = ["instanceId"]
        replication_key: str | None = "startTime"
        api_category: ClassVar[str] = "monitoring"
        requires_monitoring_api: ClassVar[bool] = True
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "instanceId",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Execution instance ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "integrationName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "integrationVersion",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration version",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Execution status",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "startTime",
                            flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Execution start time",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "endTime",
                            flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Execution end time",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "duration",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Execution duration (ms)",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "errorCode",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Error code",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "errorMessage",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Error message",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "payloadSize",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Payload size",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "processedRecords",
                            flext_meltano.FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Processed record count",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )

    class MetricsStream(FlextTapOracleOicModelsBase.StreamBase):
        """Oracle Integration Cloud Metrics Stream.

        Extracts performance and usage metrics for integrations,
        connections, and overall system health.

        """

        name: str = "metrics"
        path: str = "/monitoring/v1/metrics"
        primary_keys: ClassVar[Sequence[str]] = ["metricId", "timestamp"]
        replication_key: str | None = "timestamp"
        api_category: ClassVar[str] = "monitoring"
        requires_monitoring_api: ClassVar[bool] = True
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    flext_meltano.FlextMeltanoSingerSdk.SingerPropertiesList(
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "metricId",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric ID",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "metricName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric name",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "timestamp",
                            flext_meltano.FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Metric timestamp",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "value",
                            flext_meltano.FlextMeltanoSingerSdk.SingerNumberType(),
                            description="Metric value",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "unit",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric unit",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "tags",
                            flext_meltano.FlextMeltanoSingerSdk.SingerObjectType(),
                            description="Metric tags",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "integrationName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Related integration",
                        ),
                        flext_meltano.FlextMeltanoSingerSdk.SingerProperty(
                            "connectionName",
                            flext_meltano.FlextMeltanoSingerSdk.SingerStringType(),
                            description="Related connection",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )


__all__: list[str] = ["FlextTapOracleOicModelsStreams"]
