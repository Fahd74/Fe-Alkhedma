"""Small, side-effect-free TLS reachability probe for the hosting PoC."""

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import socket
import ssl
import time


DEFAULT_HOSTS = (
    "identitytoolkit.googleapis.com",
    "firestore.googleapis.com",
    "fcm.googleapis.com",
    "api.brevo.com",
    "api.supabase.com",
)


def probe_host(host: str, timeout: float = 3.0) -> dict[str, object]:
    """Perform DNS, TCP and TLS checks without sending an HTTP request."""
    started = time.perf_counter()
    try:
        with socket.create_connection((host, 443), timeout=timeout) as connection:
            with ssl.create_default_context().wrap_socket(
                connection, server_hostname=host
            ):
                pass
        return {
            "host": host,
            "status": "ok",
            "elapsed_ms": round((time.perf_counter() - started) * 1000, 2),
        }
    except (OSError, ssl.SSLError) as error:
        return {
            "host": host,
            "status": "failed",
            "error_type": type(error).__name__,
            "elapsed_ms": round((time.perf_counter() - started) * 1000, 2),
        }


def configured_hosts() -> list[str]:
    """Return known vendor hosts plus optional public hostnames from env."""
    extra_hosts = os.environ.get("HOSTING_POC_EXTRA_HOSTS", "")
    hosts = [*DEFAULT_HOSTS]
    hosts.extend(host.strip() for host in extra_hosts.split(",") if host.strip())
    return list(dict.fromkeys(hosts))


def main() -> None:
    results = []
    with ThreadPoolExecutor(max_workers=len(configured_hosts())) as executor:
        futures = [executor.submit(probe_host, host) for host in configured_hosts()]
        for future in as_completed(futures):
            results.append(future.result())

    for result in sorted(results, key=lambda item: str(item["host"])):
        print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
