import subprocess
import sys

result = subprocess.run([sys.executable, "-m", "pytest", "tests/test_module1.py", "--tb=short", "-v"], 
                       capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
sys.exit(result.returncode)
