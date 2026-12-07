import sys
import subprocess

result = subprocess.run([sys.executable, "-m", "pytest", "tests/test_module5.py", "-v"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
sys.exit(result.returncode)
