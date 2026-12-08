# fe_alkhedma

A new Flutter project.

## Getting Started

This project is a starting point for a Flutter application.

A few resources to get you started if this is your first Flutter project:

- [Learn Flutter](https://docs.flutter.dev/get-started/learn-flutter)
- [Write your first Flutter app](https://docs.flutter.dev/get-started/codelab)
- [Flutter learning resources](https://docs.flutter.dev/reference/learning-resources)

For help getting started with Flutter development, view the
[online documentation](https://docs.flutter.dev/), which offers tutorials,
samples, guidance on mobile development, and a full API reference.

## Repository and workspace

- GitHub repository: https://github.com/Fahd74/fe_alkhedma
- Default branch: `main`
- Use a dedicated `task/<WBS-ID>-<short-slug>` branch and open a Pull Request targeting `main`.
- Request reviewer `Fahd74` on task Pull Requests and leave them open for human review.
- `lib/`, `android/`, and `ios/` contain the Flutter application; `backend/` contains the Flask Backend.
- `docs/agent/` contains execution guidance.

## Run the Backend locally

The Backend requires Python 3.9 or newer. From the repository root, create and activate a virtual environment, then install development dependencies:

```powershell
py -3 -m venv backend/.venv
backend/.venv/Scripts/Activate.ps1
python -m pip install -r backend/requirements-dev.txt
```

Copy `.env.example` to `.env` for local overrides. Do not put real credentials in `.env.example` or commit `.env`.

From `backend/`, start the local development server:

```powershell
python -m flask --app wsgi:app run
```

The operational health check is available at `http://127.0.0.1:5000/health`.
Flask's development server is for local development only; hosting and production runtime choices are handled by their own tasks.

From `backend/`, run the Backend smoke tests:

```powershell
python -m pytest
```
