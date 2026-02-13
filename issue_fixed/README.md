# issue_fixed — environment & test automation

Quick summary

- This folder is a safe copy of the original project with dependency fixes so tests run in a modern Python environment.
- `requirements.txt` has been updated and the original was saved as `requirements.txt.orig`.
- Use the provided scripts to create `.venv`, run tests, or run the project in Docker.

Getting started (Windows)

1. Create venv and install dependencies:
   .venv\Scripts\python -m venv .venv
   .venv\Scripts\python -m pip install -U pip
   .venv\Scripts\python -m pip install -r requirements.txt

2. Run tests:
   .venv\Scripts\python -m pytest -q
   OR run `run_test.bat`

Getting started (Linux / macOS)

1. Run:
   ./setup.sh

2. Run tests:
   ./run_test.sh

Auto test runner

- `auto_test.py` will run the tests using the venv Python and write logs to `logs/test_run.log`.

Docker

- Build: `docker build -t fastdata-processor:fixed .`
- Run tests inside container: `docker run --rm fastdata-processor:fixed`

What was fixed

- Resolved mismatched/obsolete dependency pins in `requirements.txt` and aligned `pyproject.toml` so the project installs on modern Python.
- Added automation to create venv, run tests, and ignore `.venv/` in Git.

Files of interest

- `requirements.txt` — updated, pinned dependencies
- `requirements.txt.orig` — original backup
- `report.json` — describes changes and rationale
- `auto_test.py`, `run_test.*`, `setup.sh` — automation
