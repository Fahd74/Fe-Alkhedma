"""Send a single test OTP email through Brevo without logging secrets or codes."""

import argparse
import json
import os
import secrets
import sys
from pathlib import Path
from typing import Dict, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from dotenv import dotenv_values

BREVO_SEND_URL = "https://api.brevo.com/v3/smtp/email"
BREVO_SENDERS_URL = "https://api.brevo.com/v3/senders"
BREVO_ACCOUNT_URL = "https://api.brevo.com/v3/account"
BREVO_DOMAINS_URL = "https://api.brevo.com/v3/senders/domains"
REQUEST_TIMEOUT_SECONDS = 10
LOCAL_ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


def _required_env(name: str, local_config: Optional[Dict[str, Optional[str]]]) -> str:
    value = (os.environ.get(name) or (local_config or {}).get(name) or "").strip()
    if not value:
        raise ValueError(f"Required environment variable is missing: {name}")
    return value


def send_test_otp(local_config: Optional[Dict[str, Optional[str]]] = None) -> int:
    """Generate and send a test OTP; print only safe outcome metadata."""
    try:
        api_key = _required_env("BREVO_API_KEY", local_config)
        sender_email = _required_env("BREVO_SENDER_EMAIL", local_config)
        recipient_email = _required_env("POC_TEST_RECIPIENT", local_config)
    except ValueError as error:
        print(json.dumps({"outcome": "not_sent", "reason": str(error)}))
        return 2

    sender_name = (
        os.environ.get("BREVO_SENDER_NAME")
        or (local_config or {}).get("BREVO_SENDER_NAME")
        or "Home Services Marketplace"
    ).strip()
    otp = f"{secrets.randbelow(900_000) + 100_000:06d}"
    body = {
        "sender": {"email": sender_email, "name": sender_name},
        "to": [{"email": recipient_email}],
        "subject": "Home Services Marketplace test verification code",
        "textContent": f"Your test verification code is {otp}. Do not use it for a real account.",
    }
    request = Request(
        BREVO_SEND_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "accept": "application/json",
            "api-key": api_key,
            "content-type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            result = json.loads(response.read().decode("utf-8"))
            print(
                json.dumps(
                    {
                        "outcome": "accepted",
                        "provider_status": response.status,
                        "message_id": result.get("messageId"),
                    }
                )
            )
            return 0
    except HTTPError as error:
        print(json.dumps({"outcome": "failed", "provider_status": error.code}))
    except (URLError, TimeoutError, OSError, ValueError):
        print(json.dumps({"outcome": "failed", "reason": "provider_unavailable_or_invalid_response"}))
    return 1


def inspect_brevo_setup(local_config: Optional[Dict[str, Optional[str]]] = None) -> int:
    """Read sender, domain, and plan state; print only non-identifying fields."""
    try:
        api_key = _required_env("BREVO_API_KEY", local_config)
        sender_email = _required_env("BREVO_SENDER_EMAIL", local_config).casefold()
    except ValueError as error:
        print(json.dumps({"outcome": "not_checked", "reason": str(error)}))
        return 2

    domain = sender_email.rsplit("@", 1)[-1]
    headers = {"accept": "application/json", "api-key": api_key}

    def get_json(url: str) -> dict:
        request = Request(url, headers=headers, method="GET")
        with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            return json.loads(response.read().decode("utf-8"))

    try:
        senders = get_json(BREVO_SENDERS_URL).get("senders", [])
        account = get_json(BREVO_ACCOUNT_URL)
        sender = next(
            (item for item in senders if item.get("email", "").casefold() == sender_email),
            None,
        )
        try:
            domain_info = get_json(f"{BREVO_DOMAINS_URL}/{quote(domain, safe='')}")
        except HTTPError as error:
            if error.code != 404:
                raise
            domain_info = None

        email_plans = [
            item.get("type")
            for item in account.get("plan", [])
            if item.get("creditsType") == "sendLimit" and item.get("type")
        ]
        print(
            json.dumps(
                {
                    "outcome": "inspected",
                    "sender_found": sender is not None,
                    "sender_active": sender.get("active") if sender else None,
                    "domain_found": domain_info is not None,
                    "domain_verified": domain_info.get("verified") if domain_info else None,
                    "domain_authenticated": domain_info.get("authenticated") if domain_info else None,
                    "email_send_plans": email_plans,
                }
            )
        )
        return 0
    except HTTPError as error:
        print(json.dumps({"outcome": "inspection_failed", "provider_status": error.code}))
    except (URLError, TimeoutError, OSError, ValueError, AttributeError, TypeError):
        print(json.dumps({"outcome": "inspection_failed", "reason": "provider_unavailable_or_invalid_response"}))
    return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inspect",
        action="store_true",
        help="Read sender, domain, and email plan status without sending a message.",
    )
    arguments = parser.parse_args()
    local_config = dotenv_values(LOCAL_ENV_FILE)
    action = inspect_brevo_setup if arguments.inspect else send_test_otp
    sys.exit(action(local_config))
