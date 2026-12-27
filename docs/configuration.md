# Configuration

<!-- TOC START -->

<!-- TOC END -->

The tap reads one JSON file, given with `--config`. The requests themselves — token,
base path, pagination — belong to `flext-oracle-oic`.

| Setting                | Required             | Meaning                                                                              |
| ---------------------- | -------------------- | ------------------------------------------------------------------------------------ |
| `oauth_client_id`      | yes                  | Client registered in the identity domain                                             |
| `oauth_client_secret`  | yes                  | Secret of that client                                                                |
| `oauth_token_url`      | yes                  | Token endpoint of the identity domain                                                |
| `oic_url`              | yes                  | Address of the instance, without `/ic/api`                                           |
| `integration_instance` | Oracle Integration 3 | Service instance name, sent as `integrationInstance`                                 |
| `oauth_audience`       | no                   | Audience of the instance, such as `https://host`; composes both documented scopes    |
| `oauth_scope`          | no                   | Scope when no audience is given; `urn:opc:resource:consumer::all` when absent        |
| `request_timeout`      | no                   | Seconds before a request fails; 30 when absent                                       |
| `page_size`            | no                   | Records per page; 50 when absent                                                     |

A saved position ends the read of `integrations`, `connections`, `packages` and `lookups`
early: Oracle returns them by update time, and the read stops only when a page proves
that the later records are older. `libraries` is always read whole.

The command publishes these five streams. `include_infrastructure` adds `certificates`
and `adapters` only in the Python class `FlextTapOracleOic`; the command builds its
catalog before it reads the configuration.
