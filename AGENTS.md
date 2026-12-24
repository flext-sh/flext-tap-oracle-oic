# AGENTS.md — flext-tap-oracle-oic

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_tap_oracle_oic` · deps: `flext-api`, `flext-cli`, `flext-core`,
`flext-meltano`, `flext-oracle-oic`

## Overview

Singer **tap** (extractor) for Oracle Integration Cloud. Thin driver over
`flext-meltano` (ADR-006), delegating REST access to `flext-oracle-oic`.

## Structure

```text
src/flext_tap_oracle_oic/
├── api.py            # FlextTapOracleOicService(FlextMeltanoTapServiceBase)
├── tap.py            # OAuth2 client-credentials authentication
├── tap_streams.py    # stream topology (+ _models/streams.py::ALL_STREAMS)
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _models/
```

## Code Map

| Symbol                     | Kind  | Location | Role                                                |
| -------------------------- | ----- | -------- | --------------------------------------------------- |
| `FlextTapOracleOicService` | class | `api.py` | `FlextMeltanoTapServiceBase`                        |
| tap                        | code  | `tap.py` | OAuth2 auth; uses `_models/streams.py::ALL_STREAMS` |

## Conventions (specific to this package)

- Settings use `settings.TapOracleOic.*`.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Anti-Patterns / Gotchas

- **`_models/*` deliberately imports `flext_meltano` utilities directly** (not the own
  facade) to avoid facade import cycles — keep that pattern.

## Commands

```bash
make check
make test # tests/unit
```
