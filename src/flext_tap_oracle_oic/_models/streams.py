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

from flext_meltano import FlextMeltanoModels, FlextMeltanoSingerSdk, t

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
        updated_order: ClassVar[bool] = True
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        requires_design_api: ClassVar[bool] = True
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration status",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "pattern",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration pattern",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "style",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration style",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connections",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Used connections",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "endpoints",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Integration endpoints",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "trackingu.Fields",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Tracking fields",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "payloadTracking",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Payload tracking enabled",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "tracing",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Tracing enabled",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "lockedBy",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Locked by user",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "lockedFlag",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is locked",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "projectId",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "folderId",
                            FlextMeltanoSingerSdk.SingerStringType(),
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
        updated_order: ClassVar[bool] = True
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        requires_design_api: ClassVar[bool] = True
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "adapterType",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter type",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "adapterDisplayName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter display name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "adapterVersion",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connectionUrl",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Connection URL",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "securityPolicy",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Security policy",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connectionProperties",
                            FlextMeltanoSingerSdk.SingerObjectType(),
                            description="Connection properties",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "isValid",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Connection validity",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "lockedBy",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Locked by user",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "lockedFlag",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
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
        updated_order: ClassVar[bool] = True
        primary_keys: ClassVar[Sequence[str]] = ["id"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Package status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "integrations",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Included integrations",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connections",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Included connections",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "size",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Package size",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "projectId",
                            FlextMeltanoSingerSdk.SingerStringType(),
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
        updated_order: ClassVar[bool] = True
        primary_keys: ClassVar[Sequence[str]] = ["name"]
        replication_key: str | None = "lastUpdated"
        api_category: ClassVar[str] = "core"
        stream_schema: t.JsonMapping = FlextMeltanoModels.Field(
            default_factory=lambda: (
                FlextTapOracleOicModelsBase.StreamBase.schema_mapping(
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup type",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Lookup status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "valueCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of lookup values",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "defaultValue",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Default lookup value",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "isReadOnly",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is read-only",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library type",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Library version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "size",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Library size",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Usage count",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "functions",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerStringType()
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "type",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate type",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate status",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "created",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Creation timestamp",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "lastUpdated",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Last update timestamp",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "createdBy",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Created by user",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "expirationDate",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Expiration date",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "issuer",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate issuer",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "subject",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate subject",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "serialNumber",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Serial number",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "fingerprint",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Certificate fingerprint",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "usageCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "displayName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter display name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "version",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "vendor",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter vendor",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "category",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Adapter category",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "capabilities",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Adapter capabilities",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connectionTypes",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerStringType()
                            ),
                            description="Connection types",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "isCustom",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is custom adapter",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "isDeprecated",
                            FlextMeltanoSingerSdk.SingerBooleanType(),
                            description="Is deprecated",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "documentationUrl",
                            FlextMeltanoSingerSdk.SingerStringType(),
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "id",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "name",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "description",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project description",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Project status",
                        ),
                        *FlextTapOracleOicModelsBase.StreamBase.oic_common_properties(),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "folders",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
                            ),
                            description="Project folders",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "integrationCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of integrations",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connectionCount",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Number of connections",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "permissions",
                            FlextMeltanoSingerSdk.SingerArrayType(
                                FlextMeltanoSingerSdk.SingerObjectType()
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "instanceId",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Execution instance ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "integrationName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "integrationVersion",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Integration version",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "status",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Execution status",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "startTime",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Execution start time",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "endTime",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Execution end time",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "duration",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Execution duration (ms)",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "errorCode",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Error code",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "errorMessage",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Error message",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "payloadSize",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
                            description="Payload size",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "processedRecords",
                            FlextMeltanoSingerSdk.SingerIntegerType(),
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
                    FlextMeltanoSingerSdk.SingerPropertiesList(
                        FlextMeltanoSingerSdk.SingerProperty(
                            "metricId",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric ID",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "metricName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric name",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "timestamp",
                            FlextMeltanoSingerSdk.SingerDateTimeType(),
                            description="Metric timestamp",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "value",
                            FlextMeltanoSingerSdk.SingerNumberType(),
                            description="Metric value",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "unit",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Metric unit",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "tags",
                            FlextMeltanoSingerSdk.SingerObjectType(),
                            description="Metric tags",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "integrationName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Related integration",
                        ),
                        FlextMeltanoSingerSdk.SingerProperty(
                            "connectionName",
                            FlextMeltanoSingerSdk.SingerStringType(),
                            description="Related connection",
                        ),
                    ),
                )
            ),
            validate_default=True,
        )


__all__: list[str] = ["FlextTapOracleOicModelsStreams"]
