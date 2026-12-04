"""Tests for the netutil helpers."""

import socket
import threading

from netutil import first_open, is_open


def _listener():
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    threading.Thread(target=srv.accept, daemon=True).start()
    return srv


def test_is_open_true():
    srv = _listener()
    try:
        assert is_open("127.0.0.1", srv.getsockname()[1])
    finally:
        srv.close()


def test_is_open_false():
    assert not is_open("127.0.0.1", 1)


def test_first_open_returns_none():
    assert first_open("127.0.0.1", [1, 2, 3]) is None
