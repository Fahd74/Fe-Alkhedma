import json
from io import BytesIO
from urllib.error import HTTPError
from unittest.mock import patch

from tools import brevo_email_poc


def _set_test_config(monkeypatch):
    monkeypatch.setenv("BREVO_API_KEY", "test-api-key")
    monkeypatch.setenv("BREVO_SENDER_EMAIL", "verified@example.test")
    monkeypatch.setenv("POC_TEST_RECIPIENT", "inbox@example.test")


def test_success_sends_six_digit_code_and_prints_only_safe_metadata(monkeypatch, capsys):
    _set_test_config(monkeypatch)
    response = BytesIO(b'{"messageId":"<test-message-id>"}')
    response.status = 201

    with patch.object(brevo_email_poc, "urlopen", return_value=response) as send:
        assert brevo_email_poc.send_test_otp() == 0

    request = send.call_args.args[0]
    payload = json.loads(request.data)
    code = payload["textContent"].split(" is ", 1)[1].split(".", 1)[0]
    output = capsys.readouterr().out

    assert code.isdigit() and len(code) == 6
    assert request.full_url == "https://api.brevo.com/v3/smtp/email"
    assert request.get_header("Api-key") == "test-api-key"
    assert code not in output
    assert "test-api-key" not in output
    assert json.loads(output) == {
        "outcome": "accepted",
        "provider_status": 201,
        "message_id": "<test-message-id>",
    }


def test_provider_rejection_is_sanitized(monkeypatch, capsys):
    _set_test_config(monkeypatch)
    error = HTTPError(
        brevo_email_poc.BREVO_SEND_URL,
        400,
        "Bad Request",
        hdrs=None,
        fp=BytesIO(b"provider detail containing private values"),
    )

    with patch.object(brevo_email_poc, "urlopen", side_effect=error):
        assert brevo_email_poc.send_test_otp() == 1

    output = capsys.readouterr().out
    assert json.loads(output) == {"outcome": "failed", "provider_status": 400}
    assert "provider detail" not in output
    assert "test-api-key" not in output


def test_missing_configuration_does_not_attempt_delivery(monkeypatch, capsys):
    monkeypatch.delenv("BREVO_API_KEY", raising=False)

    with patch.object(brevo_email_poc, "urlopen") as send:
        assert brevo_email_poc.send_test_otp() == 2

    send.assert_not_called()
    assert json.loads(capsys.readouterr().out) == {
        "outcome": "not_sent",
        "reason": "Required environment variable is missing: BREVO_API_KEY",
    }


def test_process_environment_overrides_local_config(monkeypatch, capsys):
    _set_test_config(monkeypatch)
    response = BytesIO(b'{"messageId":"<test-message-id>"}')
    response.status = 201

    with patch.object(brevo_email_poc, "urlopen", return_value=response) as send:
        assert brevo_email_poc.send_test_otp({"BREVO_API_KEY": "local-file-key"}) == 0

    assert send.call_args.args[0].get_header("Api-key") == "test-api-key"


def test_inspection_reports_only_safe_sender_domain_and_plan_status(monkeypatch, capsys):
    _set_test_config(monkeypatch)
    responses = {
        brevo_email_poc.BREVO_SENDERS_URL: b'{"senders":[{"email":"verified@example.test","active":true}]}',
        brevo_email_poc.BREVO_ACCOUNT_URL: b'{"email":"private@example.test","plan":[{"creditsType":"sendLimit","type":"free","credits":300}]}',
        "https://api.brevo.com/v3/senders/domains/example.test": b'{"domain":"example.test","verified":true,"authenticated":true}',
    }

    def response_for(request, timeout):
        response = BytesIO(responses[request.full_url])
        response.status = 200
        return response

    with patch.object(brevo_email_poc, "urlopen", side_effect=response_for):
        assert brevo_email_poc.inspect_brevo_setup() == 0

    output = capsys.readouterr().out
    assert json.loads(output) == {
        "outcome": "inspected",
        "sender_found": True,
        "sender_active": True,
        "domain_found": True,
        "domain_verified": True,
        "domain_authenticated": True,
        "email_send_plans": ["free"],
    }
    assert "private@example.test" not in output
    assert "verified@example.test" not in output
    assert "test-api-key" not in output
