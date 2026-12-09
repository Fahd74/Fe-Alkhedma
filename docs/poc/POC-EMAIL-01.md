# POC-EMAIL-01 — Brevo OTP email delivery

**Owner:** Ramez

**Status:** Verified — Evidence Available (for the PoC scope; custom-domain verification remains an operational limitation)

## Approved behavior

- Flask generates a six-digit OTP; verification and password-reset purposes remain separate.
- Validity is five minutes; resend is allowed after 60 seconds; at most five messages per hour per email and purpose; each code allows five attempts and is single-use.
- Brevo is accessed through its transactional email API. The API key stays in the Backend environment; OTP and credentials must not appear in output or logs.
- This utility is a technical PoC only. It does not add or replace the production Authentication module.

## Run a live test

Set these variables in the process environment, an approved local secret manager, or the ignored local file `backend/.env`. The utility reads only these named values from that file; process environment values take precedence. Use a verified test sender and an inbox whose owner has authorized this test.

| Variable | Purpose |
|---|---|
| `BREVO_API_KEY` | Brevo API key; never commit it or paste it into chat. |
| `BREVO_SENDER_EMAIL` | Sender already registered and verified in Brevo. |
| `BREVO_SENDER_NAME` | Optional display name. |
| `POC_TEST_RECIPIENT` | Authorized test inbox. |

From the repository root, run:

```bash
cd backend
.venv/bin/python -m tools.brevo_email_poc
```

In PowerShell, after changing into `backend/`, use `.venv\Scripts\python.exe -m tools.brevo_email_poc`.

The tool prints only an outcome, HTTP status, and provider message ID on acceptance. It never prints the OTP, recipient address, API key, or raw provider error body. `accepted` means Brevo accepted the API request; a person must separately confirm receipt in the authorized inbox.

Run a read-only check of the configured sender, its domain verification/authentication flags, and the account's email plan types with `./.venv/bin/python -m tools.brevo_email_poc --inspect`. It does not send email and prints no account identity, email address, DNS record, or API key.

For the failed-delivery sample, keep the verified sender and authorized recipient configured, temporarily override the key with a deliberately invalid test value, then run the same command. Record the sanitized failure output and restore the real key through the secure environment manager; never put either value in a committed file or task evidence. The test key will be rejected by Brevo before an email is delivered.

## Current provider notes

- Brevo's transactional send API is `POST https://api.brevo.com/v3/smtp/email`; authenticate with the `api-key` header. A registered and verified sender is required.
- The account API reports the Free plan. Brevo's Free plan currently states 300 email sends per day with no rollover. Its help page says up to 1,000 excess transactional messages may be held in a retry queue; messages beyond that are not delivered. Capacity beyond this limited PoC remains unassessed.
- Brevo's current API limits page lists 3,600,000 requests/hour (1,000 requests/second) for `POST /v3/smtp/email` under the general limits. That API throttle does not replace the much lower Free daily email quota.
- A provider HTTP error is reduced to its status code; transport or invalid-response errors produce a generic failure result. The local tests exercise these paths without sending email.

References checked 2026-12-09: [Brevo send transactional email](https://developers.brevo.com/docs/send-a-transactional-email), [Brevo API limits](https://developers.brevo.com/docs/api-limits), [Brevo Free plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan), [Brevo sender status](https://developers.brevo.com/reference/get-senders), [Brevo domain verification status](https://developers.brevo.com/reference/get-domain-configuration), [Brevo account plan details](https://developers.brevo.com/reference/get-account).

## Evidence log

| Check | Result | Evidence / date |
|---|---|---|
| Local success-path behavior | Passed — mocked Brevo `201` response; no OTP/key in output | `.venv/bin/python -m pytest`, 2026-12-09 |
| Local provider-failure behavior | Passed — mocked provider rejection; error body omitted | `.venv/bin/python -m pytest`, 2026-12-09 |
| Real send to authorized test inbox | Brevo accepted the request (`201`); Owner confirmed inbox receipt | Message ID `202612091944.35726539051@smtp-relay.mailin.fr`, Owner confirmation in session, 2026-12-09 |
| Live provider failure | Invalid test key rejected (`401`); output contained only status and outcome | CLI output, 2026-12-09 |
| Sender verification | Confirmed — configured sender is listed and active in Brevo | Read-only Brevo API inspection, 2026-12-09 |
| Sender domain verification/authentication | No sender domain is configured for this email domain in the Brevo account; custom-domain authentication is not evidenced | Read-only Brevo API inspection, 2026-12-09 |
| Free-tier fit for this PoC | Verified for limited testing — account API reports `free`; published limit is 300 emails/day. Capacity beyond PoC usage is not assessed. | Read-only Brevo API inspection, 2026-12-09; [Free plan limit](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) |
| No production credentials committed | Confirmed — source changes contain no credentials; `backend/.env` is ignored and not staged | `git check-ignore backend/.env`, staged diff review |
