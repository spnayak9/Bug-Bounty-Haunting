# HMS Medico authorized testing workspace

This workspace is for passive, authorized testing of the HMS Medico challenge.
Confirm the published scope and rules before running active scanners or tests
that create, modify, or delete application data.

## Setup (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
pytest -m passive
```

Keep test credentials in `.env`; never commit them. Store only sanitized
evidence and avoid real patient or personal data.

