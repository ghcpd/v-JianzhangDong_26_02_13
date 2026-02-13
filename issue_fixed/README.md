# FastData Processor

A simple data processing service built with FastAPI for testing dependency management and deployment.

## 🔧 Environment Setup Issues Fixed

This project had several critical dependency issues that have been resolved:

1. **Invalid Python version** - pyproject.toml required Python >=3.14 (doesn't exist)
2. **Missing pydantic-settings** - Pydantic v2 moved BaseSettings to a separate package  
3. **Version conflicts** - requirements.txt and pyproject.toml had mismatched versions

See [report.json](report.json) for detailed information about all changes made.

## 📋 Prerequisites

- Python 3.9 or higher (Python 3.11+ recommended for best compatibility)
- pip (Python package manager)
- Git (optional, for version control)

## 🚀 Quick Start

### Windows

1. **Clone or extract the project**
   ```cmd
   cd issue_fixed
   ```

2. **Create and activate virtual environment**
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

4. **Run tests**
   ```cmd
   run_test.bat
   ```
   or
   ```cmd
   python auto_test.py
   ```

### Linux / macOS

1. **Clone or extract the project**
   ```bash
   cd issue_fixed
   ```

2. **Run automated setup** (recommended)
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

   Or **manual setup**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Run tests**
   ```bash
   chmod +x run_test.sh
   ./run_test.sh
   ```
   or
   ```bash
   python auto_test.py
   ```

## 🐳 Docker Deployment

Build and run using Docker:

```bash
# Build the image
docker build -t fastdata-processor .

# Run tests in container
docker run --rm fastdata-processor

# Run the application
docker run -p 8000:8000 fastdata-processor uvicorn app.main:app --host 0.0.0.0
```

## 🧪 Running Tests

### Method 1: Automated Test Script (Recommended)

The `auto_test.py` script automatically runs all tests and saves results to `logs/test_run.log`:

```bash
# Windows
.venv\Scripts\python.exe auto_test.py

# Linux/macOS
.venv/bin/python auto_test.py
```

### Method 2: Platform-Specific Test Scripts

**Windows:**
```cmd
run_test.bat
```

**Linux/macOS:**
```bash
./run_test.sh
```

### Method 3: Direct pytest

```bash
# Activate virtual environment first, then:
pytest tests/ -v
```

## 📁 Project Structure

```
issue_fixed/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   ├── models.py        # Pydantic models
│   ├── processor.py     # Data processing logic
│   ├── config.py        # Configuration (uses pydantic-settings)
│   └── client.py        # HTTP client with retry logic
├── tests/
│   ├── test_api.py      # API endpoint tests
│   ├── test_config.py   # Configuration tests
│   └── test_processor.py # Processor logic tests
├── logs/
│   └── test_run.log     # Auto-generated test logs
├── .venv/               # Virtual environment (excluded from git)
├── requirements.txt     # Python dependencies (fixed versions)
├── requirements.txt.backup  # Original requirements backup
├── pyproject.toml       # Project metadata and build config
├── Dockerfile           # Container deployment
├── setup.sh             # Automated setup for Linux/macOS
├── run_test.bat         # Test runner for Windows
├── run_test.sh          # Test runner for Linux/macOS
├── auto_test.py         # Automated test runner with logging
├── .gitignore           # Git ignore rules
├── report.json          # Detailed dependency fix report
└── README.md            # This file
```

## 📦 Dependencies

### Core Dependencies
- **fastapi** - Modern web framework for building APIs
- **uvicorn** - ASGI server for running FastAPI
- **pydantic** - Data validation using Python type annotations
- **pydantic-settings** - Settings management for Pydantic v2

### Data Processing
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing

### Utilities
- **httpx** - Modern HTTP client
- **tenacity** - Retry logic
- **python-dotenv** - Environment variable management
- **structlog** - Structured logging
- **python-dateutil** - Date/time utilities

### Testing
- **pytest** - Testing framework

See [requirements.txt](requirements.txt) for exact versions.

## 🔍 What Was Fixed

### 1. Python Version Requirement
- **Problem**: pyproject.toml required Python >=3.14 (doesn't exist)
- **Solution**: Changed to Python >=3.9 (practical minimum)

### 2. Pydantic v2 Migration
- **Problem**: Code used `from pydantic import BaseSettings` (Pydantic v1 style)
- **Solution**: Updated to `from pydantic_settings import BaseSettings` and added pydantic-settings package

### 3. Dependency Versions
- **Problem**: requirements.txt had old versions incompatible with pyproject.toml
- **Solution**: Updated all packages to compatible modern versions with proper wheel support

### 4. Original Tests
- ✅ All original test files remain **completely unchanged**
- ✅ All tests pass successfully
- ⚠️ One deprecation warning (not critical)

## 🛠️ Development

### Running the Application

```bash
# Activate virtual environment first

# Run the development server
uvicorn app.main:app --reload

# The API will be available at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### API Endpoints

**POST /process**
- Processes a list of numbers and returns statistics
- Request body: `[1, 2, 3, 4, 5]`
- Response: `{"mean": 3.0, "count": 5}`

Example:
```bash
curl -X POST http://localhost:8000/process \
  -H "Content-Type: application/json" \
  -d "[1, 2, 3, 4, 5]"
```

## ⚠️ Known Issues

1. **Pydantic Deprecation Warning**: The code uses class-based config which is deprecated in Pydantic v2. This doesn't affect functionality but should be updated to `ConfigDict` in a future version.

2. **Python 3.14**: If you're using Python 3.14 alpha/beta, some package versions may differ from requirements.txt as they need to use newer versions with wheel support.

## 🤝 Contributing

When contributing, please:
1. Ensure all tests pass
2. Update requirements.txt if adding new dependencies  
3. Keep pyproject.toml and requirements.txt synchronized
4. Run tests with `python auto_test.py` before committing

## 📄 License

MIT License - See project metadata for details.

## 📧 Support

For issues related to the dependency fixes, see the detailed [report.json](report.json) file.
