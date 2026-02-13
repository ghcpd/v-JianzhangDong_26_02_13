# FastDataProcessor (issue_fixed)

This directory contains a cleaned-up copy of the original project with a working
environment and deployment tooling.  All original source files are preserved;
this folder (`issue_fixed`) is where fixes and scripts live.

## Environment Setup

1. **Clone / copy** – this folder already contains all source files.
2. **Create a virtual environment** (Linux/macOS):
   ```bash
   ./setup.sh
   ```
   On Windows you can use the same script via Git Bash, or manually:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt
   ```
3. **Activate the environment** before running the app or tests:
   ```bash
   source .venv/bin/activate   # macOS/Linux
   .\.venv\Scripts\activate  # Windows
   ```

## Running Tests

- **Linux/macOS**: `./run_test.sh` either from inside the activated venv or after
  running `./setup.sh`.
- **Windows**: `run_test.bat` will call the venv and write output to
  `logs\test_run.log`.
- **Automated script**: `auto_test.py` performs the same actions in Python and
  returns the process exit code.

Test results are saved under `logs/test_run.log`.

## Docker

A simple `Dockerfile` is provided for containerized deployments.  Build and run
with:

```bash
docker build -t fastdata-processor .
docker run -p 8000:8000 fastdata-processor
```

The service will be available at `http://localhost:8000`.

## Dependencies & Changes

A `report.json` documents the dependency issues encountered and the fixes
applied to get the project working in a clean environment.  In summary:

- Updated `requirements.txt` and `pyproject.toml` to use modern versions that
  are compatible with Python 3.14.
- Added `pydantic-settings` and adjusted application code for pydantic v2.
- Fixed various mismatches between FastAPI, Starlette, and httpx versions.
- Bumped `pytest` to 9.x to avoid AST compatibility problems.

## Miscellaneous

- `.gitignore` has been updated to exclude the `.venv/` directory and other
  generated artifacts.
- The original `requirements.txt` is backed up as `requirements.txt.bak`.
- `report.json` contains a record of what was wrong and why changes were made.

Feel free to explore and modify the fixed copy without affecting the original
`issue/` directory.
