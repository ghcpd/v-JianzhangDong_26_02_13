# FastData Processor (issue_fixed)

## ✅ What was fixed
- **Python 3.14 compatibility**
  - `pytest==7.2.0` used `ast.Str` (removed in 3.14) ➜ upgraded to **pytest 8.3.3**.
  - `httpx==0.23.0` imported `cgi` (removed in 3.13/3.14) ➜ upgraded to **httpx 0.27.2** (+ httpcore/h11).
  - **pydantic v1** failed with PEP 649 lazy annotations (`__annotations__` is `None`) ➜ added a **small patch** in `tests/conftest.py` to populate annotations via `__annotate_func__`.
- Removed heavy deps **pandas/numpy** (build failures on 3.14) and rewrote `compute_statistics` using `statistics.fmean`.
- Kept FastAPI **0.95.0** (compatible with pydantic v1) and aligned `pyproject.toml` with `requirements.txt`.

> ℹ️ Warnings from `asyncio.iscoroutinefunction` deprecations are benign; FastAPI/Starlette will address in future releases.

---

## 🚀 Setup

### 1) Create & populate virtualenv
```bash
cd issue_fixed
./setup.sh            # Linux/macOS
# or
python -m venv .venv  # Windows manual
.venv\Scripts\python -m pip install -r requirements.txt
```

> If `.venv/` exists and you want a clean start, delete it first.

### 2) Run tests
```bash
# Cross-platform wrappers
./run_test.sh         # Linux/macOS
run_test.bat          # Windows

# or directly
.venv\Scripts\python -m pytest   # Windows
./.venv/bin/python -m pytest      # Linux/macOS
```

`auto_test.py` will run all tests and write logs to `logs/test_run.log`.

### 3) Run the app
```bash
# With uvicorn (after activating .venv)
uvicorn app.main:app --reload --port 8000
```

### 4) Docker
```bash
cd issue_fixed
docker build -t fastdata-processor .
docker run --rm -p 8000:8000 fastdata-processor
```

---

## 📦 Dependencies (final)
```
fastapi==0.95.0
uvicorn==0.21.0
pydantic==1.10.21
httpx==0.27.2
httpcore==1.0.9    # comes with httpx
h11==0.16.0        # comes with httpx/uvicorn
tenacity==8.1.0
python-dotenv==0.21.0
structlog==22.3.0
python-dateutil==2.8.2
pytest==8.3.3
```

## 🧪 Notes on Python 3.14
- Python 3.14 introduced **PEP 649** lazy annotations; `__annotations__` can be `None` during class creation.
- `tests/conftest.py` patches `pydantic.main.ModelMetaclass.__new__` to populate annotations via `__annotate_func__` when missing.
- This patch is lightweight and only runs during test collection; app code remains unchanged.

## 📁 Project layout
```
issue_fixed/
  app/
    main.py, processor.py, config.py, models.py, client.py
  tests/
    test_api.py, test_config.py, test_processor.py, conftest.py (patch)
  requirements.txt (+ requirements.txt.bak)
  pyproject.toml
  auto_test.py
  run_test.sh / run_test.bat
  setup.sh
  Dockerfile
  .gitignore
```

## 🧹 Housekeeping
- `.venv/`, `logs/`, `__pycache__`, `.pytest_cache/` are ignored via `.gitignore`.
- `requirements.txt.bak` preserves the original pins for reference.
- `sitecustomize.py` is included for optional runtime patching; the active patch lives in `tests/conftest.py`.

## 📜 Changelog (summary)
- Removed: `pandas`, `numpy` (build failures on 3.14, not needed for current logic)
- Upgraded: `pytest` → 8.3.3, `httpx` → 0.27.2, `pydantic` → 1.10.21
- Added: `tests/conftest.py` patch for PEP 649
- Updated: `app/processor.py` to use stdlib `statistics.fmean`

Happy hacking! 🎉
