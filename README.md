# VLC Watch Party
Everyone plays their own copy of a file; only sync messages cross the network.

| Folder | Contents | Owner |
|---|---|---|
| `client/` | C++ playback, sync, networking | A, B |
| `relay/` | Python relay server | C |
| `plugin/` | Optional VLC Lua script | A |
| `protocol/` | Message spec and examples | everyone |
| `docs/uml/` | Class diagrams | everyone |

## Build and test
    cmake -S . -B build && cmake --build build && ctest --test-dir build --output-on-failure
    pip install pytest ruff && pytest
