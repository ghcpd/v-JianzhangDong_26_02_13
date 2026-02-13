"""
Auto test runner that uses the local .venv (if present) to run all tests under tests/.
Writes a detailed log to logs/test_run.log.
"""
from __future__ import annotations

import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import List


def find_python() -> Path:
    root = Path(__file__).resolve().parent
    if os.name == "nt":
        candidate = root / ".venv" / "Scripts" / "python.exe"
    else:
        candidate = root / ".venv" / "bin" / "python"

    return candidate if candidate.exists() else Path(sys.executable)


def run_tests() -> int:
    root = Path(__file__).resolve().parent
    logs_dir = root / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / "test_run.log"

    python_exe = find_python()
    cmd: List[str] = [str(python_exe), "-m", "pytest", "-q", "tests"]

    start_ts = datetime.now(timezone.utc).isoformat()
    header = f"[auto_test] Started at {start_ts}\nUsing interpreter: {python_exe}\nCommand: {' '.join(cmd)}\n\n"

    with log_file.open("w", encoding="utf-8") as lf:
        lf.write(header)
        lf.flush()
        process = subprocess.Popen(
            cmd,
            cwd=root,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

        # Stream output to both stdout and log file
        assert process.stdout is not None
        for line in process.stdout:
            sys.stdout.write(line)
            lf.write(line)
        process.wait()
        exit_code = process.returncode
        lf.write(f"\n[auto_test] Completed with exit code {exit_code}\n")
    return exit_code


if __name__ == "__main__":
    code = run_tests()
    sys.exit(code)
