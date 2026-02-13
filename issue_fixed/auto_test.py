import subprocess
import sys
import os
import datetime
from pathlib import Path


def main() -> int:
    project_root = Path(__file__).resolve().parent
    logs_dir = project_root / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_file = logs_dir / "test_run.log"

    # Determine virtual environment python executable
    venv_path = project_root / ".venv"
    if os.name == "nt":
        py_exe = venv_path / "Scripts" / "python.exe"
    else:
        py_exe = venv_path / "bin" / "python"

    if not py_exe.exists():
        print(f"[auto_test] ERROR: .venv python not found at {py_exe}", file=sys.stderr)
        return 1

    cmd = [str(py_exe), "-m", "pytest", "-q", "--disable-warnings", "--maxfail", "1", "tests"]
    started = datetime.datetime.now().isoformat()
    with log_file.open("a", encoding="utf-8") as lf:
        lf.write(f"\n===== Test run started: {started} =====\n")
        lf.write(f"Command: {' '.join(cmd)}\n")
        lf.flush()
        proc = subprocess.Popen(cmd, cwd=project_root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        assert proc.stdout is not None
        for line in proc.stdout:
            sys.stdout.write(line)
            lf.write(line)
        proc.wait()
        lf.write(f"===== Test run finished with exit code {proc.returncode} =====\n")
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
