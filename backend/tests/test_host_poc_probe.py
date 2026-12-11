from pathlib import Path
import socket
import ssl
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import host_poc_probe


def test_probe_host_reports_success_and_elapsed_time(monkeypatch):
    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

    class FakeContext:
        def wrap_socket(self, connection, server_hostname):
            assert server_hostname == "example.test"
            return connection

    monkeypatch.setattr(
        socket,
        "create_connection",
        lambda *_args, **_kwargs: FakeConnection(),
    )
    monkeypatch.setattr(ssl, "create_default_context", FakeContext)

    result = host_poc_probe.probe_host("example.test")

    assert result["host"] == "example.test"
    assert result["status"] == "ok"
    assert result["elapsed_ms"] >= 0


def test_probe_host_reports_network_failure_without_error_details(monkeypatch):
    def fail_connection(*_args, **_kwargs):
        raise TimeoutError("sensitive network diagnostic")

    monkeypatch.setattr(socket, "create_connection", fail_connection)

    result = host_poc_probe.probe_host("example.test")

    assert result["status"] == "failed"
    assert result["error_type"] == "TimeoutError"
    assert "sensitive network diagnostic" not in str(result)
