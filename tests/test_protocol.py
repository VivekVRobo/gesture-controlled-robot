import pytest

from gesture_robot.gestures import Command
from gesture_robot.protocol import CommandSender, encode_command


def test_encoding():
    assert encode_command(Command.FORWARD) == b"F\n"
    assert encode_command(Command.STOP) == b"S\n"


@pytest.mark.parametrize(
    "interval",
    [0, -0.01, float("nan"), float("inf"), float("-inf"), True, "0.08"],
)
def test_sender_rejects_invalid_rate_limit(interval):
    with pytest.raises(ValueError, match="min_interval_s"):
        CommandSender(min_interval_s=interval)


def test_sender_enforces_positive_rate_limit(monkeypatch):
    class FakeSerial:
        def __init__(self):
            self.writes = []

        def write(self, payload):
            self.writes.append(payload)

    clock = iter([10.0, 10.02, 10.08])
    monkeypatch.setattr("gesture_robot.protocol.time.monotonic", lambda: next(clock))
    serial = FakeSerial()
    sender = CommandSender(serial_port=serial, min_interval_s=0.08)

    assert sender.send(Command.FORWARD) is True
    assert sender.send(Command.FORWARD) is False
    assert sender.send(Command.FORWARD) is True
    assert serial.writes == [b"F\n", b"F\n"]
