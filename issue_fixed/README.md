# FastData Processor

A simple, production-ready data processing service built with FastAPI for dependency upgrade testing and environment setup documentation.

## Overview

This project demonstrates best practices for:
- Modern Python dependency management
- Virtual environment setup and configuration
- Testing with pytest
- Containerization with Docker
- Cross-platform deployment (Windows, Linux, macOS)
- Automated testing and logging

## Fixed Issues

This project was updated to fix critical dependency and environment issues:

- ✓ **Python Version**: Fixed invalid Python 3.14 requirement (updated to Python >=3.9)
- ✓ **Pydantic Compatibility**: Updated from v1 to v2 API (BaseSettings → pydantic_settings)
- ✓ **Package Versions**: Modernized all dependencies with latest compatible versions
- ✓ **Configuration**: Updated to use Pydantic v2 ConfigDict

See `report.json` for detailed information about all changes made.

## Quick Start

### Windows Setup

```batch
# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
run_test.bat
```

### Linux / macOS Setup

```bash
# Make scripts executable (first time only)
chmod +x setup.sh run_test.sh auto_test.py

# Run setup script
./setup.sh

# Run tests
./run_test.sh
```

## Project Structure

```
issue_fixed/
├── app/               # Application code
│   ├── __init__.py
│   ├── main.py        # FastAPI application
│   ├── models.py      # Pydantic models
│   ├── processor.py   # Data processing logic
│   └── config.py      # Settings and configuration
├── tests/             # Test suite
│   ├── test_api.py    # API endpoint tests
│   ├── test_config.py # Configuration tests
│   └── test_processor.py # Data processor tests
├── logs/              # Test execution logs (created at runtime)
├── .venv/             # Virtual environment (created during setup)
├── pyproject.toml     # Project metadata and dependencies
├── requirements.txt   # Pinned dependencies for pip
├── Dockerfile         # Docker container configuration
├── setup.sh           # Setup script for Unix/Linux/macOS
├── run_test.bat       # Test runner for Windows
├── run_test.sh        # Test runner for Unix/Linux/macOS
├── auto_test.py       # Automated test runner with logging
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## Running Tests

### Option 1: Using Platform-Specific Scripts (Recommended)

**Windows:**
```batch
run_test.bat
```

**Linux/macOS:**
```bash
./run_test.sh
```

### Option 2: Using Auto-Test Script

```bash
python auto_test.py
```

This will:
- Run all tests in the `tests/` folder
- Generate detailed test results
- Save output to `logs/test_run.log`
- Create JUnit XML report in `logs/test_results.xml`

### Option 3: Direct Pytest

```bash
# Activate virtual environment first
# Windows: .\.venv\Scripts\activate
# Unix: source .venv/bin/activate

pytest tests/ -v
```

## Running the Application

### Using Uvicorn Directly

```bash
# Activate virtual environment
# Windows: .\.venv\Scripts\activate
# Unix: source .venv/bin/activate

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`
- Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Using Docker

```bash
# Build the Docker image
docker build -t fastdata-processor .

# Run the container
docker run -p 8000:8000 fastdata-processor
```

## API Endpoints

### POST /process
Process a list of numerical data and compute statistics.

**Request:**
```json
{
  "data": [1, 2, 3, 4, 5]
}
```

**Response:**
```json
{
  "mean": 3.0,
  "count": 5
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/process" \
  -H "Content-Type: application/json" \
  -d '{"data":[1,2,3]}'
```

## Environment Variables

Create a `.env` file in the project root to customize settings:

```env
APP_NAME=FastDataProcessor
RETRY_COUNT=3
```

## Dependency Management

### Adding New Dependencies

1. Update `requirements.txt` for development
2. Update `pyproject.toml` for production consistency
3. Reinstall: `pip install -r requirements.txt`

### Current Dependencies

**Core:**
- `fastapi>=0.110.0` - Modern web framework
- `uvicorn>=0.29.0` - ASGI server
- `pydantic>=2.6.0` - Data validation
- `pydantic-settings>=2.0.0` - Settings management

**Data Processing:**
- `pandas>=2.2.0` - Data manipulation
- `numpy>=1.26.0` - Numerical computing

**Utilities:**
- `httpx>=0.27.0` - HTTP client
- `python-dotenv>=1.0.0` - Environment variable loading
- `python-dateutil>=2.9.0` - Date utilities
- `tenacity>=8.2.0` - Retry logic
- `structlog>=24.1.0` - Structured logging

**Testing:**
- `pytest>=8.0.0` - Testing framework

## Deployment

### Docker Deployment

```bash
# Build image
docker build -t fastdata-processor:latest .

# Push to registry
docker tag fastdata-processor:latest myregistry/fastdata-processor:latest
docker push myregistry/fastdata-processor:latest

# Run in production
docker run -d \
  --name fastdata-processor \
  -p 8000:8000 \
  -e APP_NAME="FastDataProcessor" \
  -e RETRY_COUNT=5 \
  myregistry/fastdata-processor:latest
```

### Server Deployment

1. Copy project to server
2. Run `./setup.sh` on Linux/macOS
3. Configure with environment variables
4. Run: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
5. Use a production ASGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn app.main:app -w 4 --worker-class uvicorn.workers.UvicornWorker
```

## Testing Details

All tests pass without modification:

```
tests/test_api.py::test_process_endpoint PASSED
tests/test_config.py::test_settings PASSED
tests/test_processor.py::test_compute_statistics PASSED

============================== 3 passed ==============================
```

### Test Coverage

- **test_api.py**: API endpoint functionality
- **test_config.py**: Configuration and settings loading
- **test_processor.py**: Data processing logic

## Troubleshooting

### Virtual Environment Issues

```bash
# Remove and recreate virtual environment
rm -rf .venv  # or: rmdir /s .venv (Windows)
python -m venv .venv
pip install -r requirements.txt
```

### Import Errors

Ensure virtual environment is activated:
```bash
# Windows
.\.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

### pytest Not Found

Install pytest:
```bash
pip install pytest
```

### Port Already in Use

Use a different port:
```bash
uvicorn app.main:app --port 8001
```

## File Backups

- **requirements.txt.backup**: Original requirements.txt (before updates)

## Configuration Files

- **pyproject.toml**: Project metadata, dependencies, and tool configuration
- **report.json**: Detailed report of all dependency changes and fixes

## License

MIT

## Support

For issues or questions:
1. Check `report.json` for dependency change information
2. Review test logs in `logs/test_run.log`
3. Check application output when running locally
