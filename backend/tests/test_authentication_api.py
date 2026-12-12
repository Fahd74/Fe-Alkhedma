from alkhedma_backend import create_app
from alkhedma_backend.application.authentication import OtpRateLimitError
from alkhedma_backend.modules.authentication.otp import OtpIssueDecision, OtpPurpose


class AccountLookup:
    def __init__(self, exists=False):
        self.exists = exists
        self.lookups = []

    def email_exists(self, email):
        self.lookups.append(email)
        return self.exists


class OtpService:
    def __init__(self, error=None):
        self.error = error
        self.requests = []

    def request_code(self, email, purpose, *, eligible=True):
        self.requests.append((email, purpose, eligible))
        if self.error:
            raise self.error


def build_app(*, lookup=None, service=None, reset_service=None):
    class TestConfig:
        APP_ENV = "test"
        LOG_LEVEL = "ERROR"
        SECRET_KEY = "test-only"
        AUTH_OTP_SERVICE = service or OtpService()
        AUTH_ACCOUNT_LOOKUP = lookup or AccountLookup()
        AUTH_PASSWORD_RESET_SERVICE = reset_service

    return create_app(TestConfig)


def test_registration_otp_returns_contract_envelope_and_does_not_disclose_existing_email():
    lookup = AccountLookup(exists=True)
    service = OtpService()
    app = build_app(lookup=lookup, service=service)

    response = app.test_client().post(
        "/api/v1/auth/registration-otp",
        json={"email": "person@example.com"},
        headers={"X-Request-ID": "request-1"},
    )

    assert response.status_code == 202
    assert response.get_json() == {"data": {"accepted": True}, "meta": {"requestId": "request-1"}}
    assert service.requests == [("person@example.com", OtpPurpose.EMAIL_VERIFICATION, False)]


def test_password_reset_otp_is_generic_for_unknown_email():
    lookup = AccountLookup(exists=False)
    service = OtpService()
    response = build_app(lookup=lookup, service=service).test_client().post(
        "/api/v1/auth/password-reset-otp", json={"email": "person@example.com"}
    )

    assert response.status_code == 202
    assert response.get_json()["data"] == {"accepted": True}
    assert service.requests == [("person@example.com", OtpPurpose.PASSWORD_RESET, False)]


def test_registered_email_is_eligible_for_password_reset():
    lookup = AccountLookup(exists=True)
    service = OtpService()
    response = build_app(lookup=lookup, service=service).test_client().post(
        "/api/v1/auth/password-reset-otp", json={"email": "person@example.com"}
    )

    assert response.status_code == 202
    assert service.requests == [("person@example.com", OtpPurpose.PASSWORD_RESET, True)]


def test_rate_limit_uses_shared_contract_error_envelope():
    service = OtpService(OtpRateLimitError(OtpIssueDecision.RESEND_TOO_SOON))
    response = build_app(service=service).test_client().post(
        "/api/v1/auth/registration-otp", json={"email": "person@example.com"}
    )

    assert response.status_code == 429
    assert response.get_json()["error"]["code"] == "RATE_LIMITED"
    assert "requestId" in response.get_json()["meta"]


def test_invalid_body_and_unconfigured_services_fail_with_safe_errors():
    client = build_app().test_client()
    missing = client.post("/api/v1/auth/registration-otp", json={})
    malformed = client.post("/api/v1/auth/password-reset-otp", data="{", content_type="application/json")
    unavailable = create_app().test_client().post(
        "/api/v1/auth/registration-otp", json={"email": "person@example.com"}
    )

    assert missing.status_code == 422
    assert malformed.status_code == 400
    assert unavailable.status_code == 503


def test_password_reset_validates_contract_and_requires_idempotency_key():
    client = build_app().test_client()
    body = {
        "email": "person@example.com", "verificationCode": "123456",
        "newPassword": "long-password",
    }
    invalid = client.post("/api/v1/auth/password-reset", json={**body, "extra": True})
    missing_key = client.post("/api/v1/auth/password-reset", json=body)

    assert invalid.status_code == 422
    assert missing_key.status_code == 400


def test_password_reset_returns_acknowledgement_with_idempotency_key():
    class ResetService:
        def reset(self, **kwargs):
            assert kwargs["key"] == "00000000-0000-4000-8000-000000000001"
            assert kwargs["code"] == "123456"
            return {"accepted": True}

    body = {
        "email": "person@example.com", "verificationCode": "123456",
        "newPassword": "long-password",
    }
    response = build_app(reset_service=ResetService()).test_client().post(
        "/api/v1/auth/password-reset", json=body,
        headers={"Idempotency-Key": "00000000-0000-4000-8000-000000000001"},
    )

    assert response.status_code == 200
    assert response.get_json()["data"] == {"accepted": True}
