# Serial Protocol Contract

This document defines the software-side serial contract between the Python gesture controller and the Arduino receiver.

## Frame format

Each command is one ASCII command byte followed by a newline (`\\n`).

| Command | Byte | Meaning |
|---|---|---|
| STOP | `S\\n` | Stop both motors |
| LEFT | `L\\n` | Turn left |
| RIGHT | `R\\n` | Turn right |
| REVERSE | `B\\n` | Drive backward |
| FORWARD | `F\\n` | Drive forward |

The Python implementation encodes commands with ASCII and always terminates the frame with a newline.

## Sender rate limiting

The Python `CommandSender` applies a minimum interval between repeated identical commands.

- A changed command is sent immediately.
- An unchanged command is suppressed until `min_interval_s` has elapsed.
- `force=True` bypasses the interval.
- The sender uses `time.monotonic()`, so elapsed-time decisions are not affected by wall-clock adjustments.

This rate limit is a software transport behavior. It is not a substitute for the Arduino watchdog or a physical emergency stop.

## Receiver-side safety boundary

The Arduino receiver is responsible for its independent command-loss watchdog. The Python sender must not be treated as the sole safety mechanism.

The project README documents the current watchdog contract as a motor stop after 500 ms without a valid command.

## Example

A forward command on the wire is:

`F\\n`

A stop command is:

`S\\n`

No JSON, framing header, checksum, or binary payload is currently part of this software contract.

## Validation boundary

The protocol contract is covered by deterministic software tests in `tests/test_protocol.py`. These tests use a fake serial transport and do not claim serial reliability, radio/USB transport reliability, motor response, or physical robot performance.