import os
import subprocess
import sys


def main():
    # determine python executable inside venv
    if os.name == "nt":
        py = os.path.join(".venv", "Scripts", "python.exe")
    else:
        py = os.path.join(".venv", "bin", "python")

    if not os.path.exists(py):
        print("Virtual environment not found - run setup.sh first.")
        sys.exit(1)

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "test_run.log")

    with open(log_file, "w") as f:
        proc = subprocess.run([py, "-m", "pytest", "-q"], stdout=f, stderr=subprocess.STDOUT)
    print(f"Tests finished with exit code {proc.returncode}. Output saved to {log_file}")
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()
