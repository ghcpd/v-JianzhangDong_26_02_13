# FastData Processor

A simple data processing service built with FastAPI.

## Setup

### Prerequisites
- Python 3.11+
- pip

### Installation

#### Windows
Run the setup script:
```bash
setup.bat  # Not provided, use manual setup
```

Or manually:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

#### Linux/macOS
Run the setup script:
```bash
chmod +x setup.sh
./setup.sh
```

Or manually:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Application

After setup, activate the virtual environment and run:
```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

## Running Tests

#### Windows
```bash
run_test.bat
```

#### Linux/macOS
```bash
chmod +x run_test.sh
./run_test.sh
```

Or manually:
```bash
# Activate venv first
python -m pytest tests/ -v
```

### Automated Test Runner
Run the automated test script:
```bash
python auto_test.py
```

This will run all tests and save results to `logs/test_run.log`.

## API Endpoints

- `POST /process`: Process data and return statistics
  - Input: JSON array of numbers
  - Output: JSON with mean and count

## Docker

Build and run with Docker:
```bash
docker build -t fastdata-processor .
docker run -p 8000:8000 fastdata-processor
```