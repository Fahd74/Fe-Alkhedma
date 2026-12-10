# POC-HOST-01 — Flask Hosting Proof of Concept

## Scope

Non-production Flask smoke deployment on Render Free. PythonAnywhere Free is evaluated only if Render cannot meet the HTTPS, health-check, runtime, or outbound-connectivity criteria. No database, persistent disk, worker, cron job, payment method, or paid service is part of this PoC.

The Blueprint uses the `backend/` root, Python `3.14.10`, Frankfurt region, one Free web-service instance, the existing `/health` endpoint, and the task branch containing `render.yaml`. It runs a read-only TLS handshake probe before Gunicorn starts. The probe logs only host, pass/fail, elapsed time, and exception type; it sends no credentials or HTTP requests. `HOSTING_POC_EXTRA_HOSTS` may contain comma-separated public hostnames when a project-specific hostname is needed; never place secrets in it.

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
