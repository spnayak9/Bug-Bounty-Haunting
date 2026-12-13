# Repository Guidelines

## Project Structure & Module Organization

This repository is an authorized security-testing workspace for the HMS Medico
training challenge. Python tests live in `tests/`; shared pytest fixtures and
environment loading belong in `tests/conftest.py`. Name test modules
`test_<feature>.py`. Configuration is stored in `pytest.ini`, while pinned
dependencies are listed in `requirements.txt`. Record only sanitized,
evidence-backed outcomes in `results.md`. Store temporary artifacts under
`evidence/` and generated reports under `reports/`; both directories are
ignored by Git. The local `.venv/` and `.env` are also untracked.

## Build, Test, and Development Commands

Run commands from the repository root in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
pytest -m passive
pytest --collect-only -q
python -m pip check
```

The first command activates the existing Python 3.12 environment. The next two
install Python and browser dependencies. `pytest -m passive` runs read-only
checks; collection verifies test discovery without contacting the target.
`pip check` validates dependency consistency.

## Coding Style & Naming Conventions

Use four-space indentation, PEP 8 formatting, type annotations for fixtures and
helpers, and short docstrings that state test intent. Use `snake_case` for
functions and variables, `UPPER_CASE` for constants, and descriptive test names
such as `test_homepage_responds`. Keep network clients bounded with explicit
timeouts and an identifiable training user agent. No formatter or linter is
currently configured; keep imports grouped as standard library, third party,
then local modules.

## Testing Guidelines

Tests use pytest 9. Mark non-mutating remote checks with
`@pytest.mark.passive`. A test must assert a specific expected behavior and must
not treat every missing header as a vulnerability. Add reusable configuration
through fixtures rather than hard-coded credentials. Run the passive suite
before submitting changes. No coverage threshold is currently defined.

## Commit & Pull Request Guidelines

History is minimal; the existing commit uses a concise, imperative summary
(`Initialize the codex testing setup`). Follow that style and keep unrelated
changes separate. Pull requests should describe scope, commands run, results,
and any limitations. Link the relevant challenge issue when available. Include
only sanitized logs or screenshots and explain any new dependency.

## Security & Configuration Tips

Keep secrets in `.env`, never in tests or reports. Use synthetic data only.
Do not crawl, scan, or send requests without explicit authorization. Redact
credentials, tokens, cookies, and personal data. Document findings only when
supported by supplied notes and sanitized evidence; label speculation as an
unconfirmed hypothesis.
