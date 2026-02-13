# FastData Processor (issue_fixed)

This directory contains a fixed, self-contained copy of the original project. Dependencies were adjusted to work on the current environment (Python 3.14) and all tests pass without modifying test files.

## ✅ Quick start

### Windows
```powershell
cd issue_fixed
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
```
Or simply:
```powershell
cd issue_fixed
run_test.bat
```

### macOS/Linux
```bash
cd issue_fixed
./setup.sh            # creates fresh .venv, installs deps
source .venv/bin/activate
pytest -q             # or: ./run_test.sh
```

### Automated test runner
```bash
cd issue_fixed
python auto_test.py   # uses .venv if present, writes logs/test_run.log
```

## 🔧 Scripts
- `setup.sh` – creates a fresh `.venv`, upgrades pip/setuptools/wheel, installs `requirements.txt`. Set `INSTALL_DATA_DEPS=1` to attempt pandas/numpy (may fail on Python 3.14).
- `run_test.sh` / `run_test.bat` – ensure `.venv` exists, then call `auto_test.py`.
- `auto_test.py` – runs `pytest -q tests`, streams to console, logs to `logs/test_run.log`.

## 🐳 Docker
```bash
cd issue_fixed
# build
docker build -t fastdata-processor:latest .
# run
docker run --rm -p 8000:8000 fastdata-processor:latest
```
The Docker image uses `python:3.11-slim` and installs only the core dependencies. App entrypoint: `uvicorn app.main:app --host 0.0.0.0 --port 8000`.

## 📦 Dependencies (fixed)
- Core: `fastapi==0.95.0`, `uvicorn==0.21.0`, `pydantic==1.10.26`, `httpx==0.27.2` (fixes stdlib `cgi` removal), `httpcore==1.0.9`, `h11==0.16.0`, `tenacity==8.1.0`, `python-dotenv==0.21.0`, `structlog==22.3.0`, `python-dateutil==2.8.2`
- Test: `pytest==8.3.4`
- Optional (guarded): `pandas==1.5.3`, `numpy==1.23.5` (commented out; likely unavailable for Python 3.14)

> See `report.json` for detail on what was wrong and how it was fixed. Original `requirements.txt` preserved as `requirements.original.txt`.

## 🧪 Tests
Tests live in `tests/` and were **not** modified. Run via:
```bash
.venv/bin/python -m pytest -q  # posix
.\.venv\Scripts\python.exe -m pytest -q  # Windows
```

## 📁 Structure
```
issue_fixed/
  app/
  tests/
  requirements.txt
  requirements.original.txt
  pyproject.toml
  Dockerfile
  setup.sh
  run_test.sh
  run_test.bat
  auto_test.py
  logs/
  report.json
```

## ⚠️ Notes
- The original pin `numpy==1.23.5` fails to build on Python 3.14 due to `pkgutil.ImpImporter` removal. We refactored `app/processor.py` to avoid mandatory numpy/pandas.
- `pydantic>=2` (from original `pyproject.toml`) fails because `pydantic-core` requires a Rust toolchain; we pinned to `pydantic==1.10.26`, which matches FastAPI 0.95 and has a cp314 wheel.
- If you need pandas/numpy, try using Python ≤3.12 or install via `INSTALL_DATA_DEPS=1 ./setup.sh` (may still require system build tools).
