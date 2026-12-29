# Protocol v1 (draft)
UTF-8 JSON, one object per line, over TCP. Every message has `type` (string), `v` (1) and `seq` (integer).

| type | direction | fields |
|---|---|---|
| `join` | client to relay | `room`, `user_id`, `file_hash` |
| `state` | both ways | `paused`, `position_ms`, `server_time_ms` (set by relay) |
| `ping` | client to relay | `t0` (client ms) |
| `pong` | relay to client | `t0` (echoed), `server_time_ms` |

Unknown fields are ignored. Invalid JSON, unknown `type` or wrong `v`: drop the message and log it.
Lines over 4096 bytes: close the connection.
