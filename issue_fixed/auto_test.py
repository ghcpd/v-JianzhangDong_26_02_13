import os
import platform
import subprocess
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

if platform.system() == "Windows":
    py = Path('.venv') / 'Scripts' / 'python.exe'
else:
    py = Path('.venv') / 'bin' / 'python'

if not py.exists():
    raise SystemExit('.venv not found — run setup script first (setup.sh)')

cmd = [str(py), "-m", "pytest", "-q"]
print('Running:', ' '.join(cmd))
with open(LOG_DIR / 'test_run.log', 'w', encoding='utf-8') as f:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    f.write(proc.stdout.decode())

if proc.returncode == 0:
    print('Tests passed — see logs/test_run.log')
else:
    print('Tests failed — see logs/test_run.log')

raise SystemExit(proc.returncode)