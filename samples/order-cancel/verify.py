import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
result = subprocess.run(
    [sys.executable, "-B", "-m", "unittest", "-v", "test_order"], cwd=root
)
sys.exit(result.returncode)
