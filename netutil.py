"""Small helpers for checking TCP reachability."""

import socket


def is_open(host, port, timeout=2.0):
    """Return True when a TCP connect to host:port succeeds."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def first_open(host, ports, timeout=2.0):
    """Return the first reachable port from ports, or None."""
    for port in ports:
        if is_open(host, port, timeout=timeout):
            return port
    return None
