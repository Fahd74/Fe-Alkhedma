# POC-HOST-01 — Flask Hosting Proof of Concept

## Scope

Non-production Flask smoke deployment on Render Free. PythonAnywhere Free is evaluated only if Render cannot meet the HTTPS, health-check, runtime, or outbound-connectivity criteria. No database, persistent disk, worker, cron job, payment method, or paid service is part of this PoC.

`render.yaml` defines one web service with the `backend/` root, Python `3.14.10`, Frankfurt region, the existing `/health` endpoint, and the task branch. This is repository configuration only; it does not mean a Render resource exists. The service runs a read-only TLS handshake probe before Gunicorn starts. The probe logs only host, pass/fail, elapsed time, and exception type; it sends no credentials or HTTP requests. `HOSTING_POC_EXTRA_HOSTS` may contain comma-separated public hostnames when a project-specific hostname is needed; never place secrets in it.

## Local checks

Run the backend checks from `backend/` so the existing editable install in
`requirements.txt` resolves to the backend project:

```powershell
Push-Location backend
python -m pip install -r requirements-dev.txt -r requirements-hosting.txt
python -m pytest
Pop-Location
```

The first command includes the existing backend smoke tests. The host-probe tests mock network sockets; they do not claim live connectivity. The smoke script requires HTTPS by default; `-AllowHttpForLocal` is only for a local development server.

## Render deployment checks

After an authorized Blueprint sync and a successful `Live` deploy:

```powershell
./backend/tools/hosting_smoke.ps1 -BaseUrl https://<service>.onrender.com -Mode warm -Samples 5 -OutputCsv (Join-Path $env:TEMP "hosting-warm.csv")
./backend/tools/hosting_smoke.ps1 -BaseUrl https://<service>.onrender.com -Mode cold -Samples 3 -IdleMinutes 16 -OutputCsv (Join-Path $env:TEMP "hosting-cold.csv")
```

Keep measurement CSVs out of Git. The cold run waits long enough to cross Render Free's documented idle spin-down interval before each sample. Record each sample's UTC timestamp, HTTP status, body, elapsed time, deployment ID, and matching startup/runtime logs.

The startup TLS probe checks Firebase Identity Toolkit, Firestore, FCM, Brevo, and Supabase API hostnames. It verifies DNS/TCP/TLS reachability only; it does not prove authentication, application permissions, or provider service health. Use `HOSTING_POC_EXTRA_HOSTS` for a project-specific public hostname if required.

## Evidence and recommendation

Record the test URL, live deploy ID and commit, first-live timestamp, warm/cold measurements, health responses, startup/runtime logs, outbound probe results, observed process/worker and persistence limits, and current workspace usage/billing constraints. The recommendation must state pass/fail for Render and whether the PythonAnywhere fallback was required. Do not infer production suitability from this test deployment.

## Hosting attempt and fallback assessment — 2026-12-10

### Render Dashboard attempt — blocked by the no-card constraint

- The workspace showed the **Hobby** plan and no card on file. A direct Dashboard Web Service form was configured from `render.yaml`: one service, the PoC branch, Frankfurt, `backend/`, the declared build/start commands, health check `/health`, three declared environment variables, auto-deploy off, and the **Free ($0/month)** compute plan.
- Clicking **Deploy web service** opened an **Add Card** form. It requested payment-card details and displayed a temporary `$1 USD` authorization notice. No card or payment details were entered; the form was cancelled. No service, deploy, database, worker, disk, or other Render resource was created. No Blueprint sync was approved or applied.
- A message containing Blueprint ID `exs-dcd1b6942hec738nna0g` and `need_payment_info` was sent through Render's Dashboard support chat. The AI agent said the card prompt is expected and that a card is required to continue, including for a Free Web Service. This was an AI-agent reply; a human support response or ticket was not confirmed.
- **Result: blocked / failed under this PoC's no-payment-method requirement.** There is no live URL or deploy ID, so HTTPS health, startup/runtime logs, warm/cold timings, and deployed outbound connectivity were not tested. The local checks above do not substitute for those live results.

### PythonAnywhere Free — not a drop-in fallback

Official PythonAnywhere documentation checked on 2026-12-10 lists Python versions only through **3.13**, while this PoC pins Python **3.14.10**. Its current free-account documentation lists one web app, one worker, 512 MiB of disk, and a one-month expiry. Free outbound internet is restricted to an allowlist and routed through a proxy. Although the published allowlist includes the relevant Google, Brevo, and Supabase domains, this PoC's probe opens raw TCP sockets and performs TLS directly; that exact probe has not been shown to work through PythonAnywhere Free's proxy. No PythonAnywhere account or app was created, and no live runtime or egress check was performed.

- **Result: not verified and not suitable as-is.** The Python version alone prevents it from meeting the current runtime criterion without changing the PoC baseline. The outbound TLS probe would also need a compatible path and live evidence before this fallback could pass.

### Recommendation

Keep the no-billing constraint in force and do not add a payment method. Record Render as blocked for this account/setup and PythonAnywhere Free as an unverified, incompatible-as-configured fallback; no host has passed the hosting PoC. Revisit PythonAnywhere only after the Owner approves a Python 3.13 runtime and a proxy-compatible outbound check, or evaluate another no-card host against the same HTTPS, health, runtime, and egress criteria. Do not claim the Hosting/External Services Gate passed until a live deployment supplies the URL, health response, logs, timings, and outbound results.

References checked: [Render support guidance](https://render.com/docs/troubleshooting-deploys), [PythonAnywhere supported Python versions](https://help.pythonanywhere.com/pages/PythonVersions/), [free-account limits](https://help.pythonanywhere.com/pages/FreeAccountsFeatures), [free-account outbound proxy restrictions](https://help.pythonanywhere.com/pages/403ForbiddenError), and the [allowlisted hostnames](https://www.pythonanywhere.com/whitelist/).
