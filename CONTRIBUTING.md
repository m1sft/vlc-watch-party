# Contributing

## Style guides
- C++17: [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html), except the naming below and 4-space indent, 100 columns.
- Python 3.11+: [PEP 8](https://peps.python.org/pep-0008/), 100 columns, type hints on public functions.
- Lua: [LuaRocks style guide](https://github.com/luarocks/lua-style-guide).
- Commits: [Conventional Commits](https://www.conventionalcommits.org/), e.g. `feat(relay): add rooms`.

## Naming
| Item | C++ | Python / Lua |
|---|---|---|
| Classes | `SyncController` | `RelayServer` |
| Functions | `seekTo` | `seek_to` |
| Variables | `positionMs` | `position_ms` |
| Private members | `offsetMs_` | `_offset_ms` (Python) |
| Constants | `kSeekThresholdMs` | `SEEK_THRESHOLD_MS` |

Put units in names (`Ms`, `Bytes`). JSON fields are `snake_case`.

## Workflow
1. Open an issue, then branch from `main`: `feat/12-clock-sync`.
2. Keep pull requests small. One teammate approves; checks must pass.
3. Squash merge, using a Conventional Commits title.
4. No more than two tasks per person in progress.

Protocol changes need approval from both teammates and updated examples.
