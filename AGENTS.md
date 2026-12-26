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
├── tap.py            # settings, stream catalog and the client of flext-oracle-oic
├── extract.py        # reads one stream page by page
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _models/
```

## Code Map

| Symbol                     | Kind  | Location | Role                                                |
| -------------------------- | ----- | -------- | --------------------------------------------------- |
| `FlextTapOracleOicService` | class | `api.py` | `FlextMeltanoTapServiceBase`                        |
| `FlextTapOracleOic`        | class | `tap.py` | Settings, stream catalog, client of the OIC library |

## Conventions (specific to this package)

- Settings use `settings.TapOracleOic.*`.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (Rope rules + make mod): ADR-014.

## Anti-Patterns / Gotchas

- **`_models/*` deliberately imports `flext_meltano` utilities directly** (not the own
  facade) to avoid facade import cycles — keep that pattern.

## Commands

```bash
make check
make test # tests/unit
```
