import subprocess
import sys
result = subprocess.run([sys.executable, "check.py"], capture_output=True, text=True, cwd=r"c:\Users\hp\Workspaces\FinnacleDesk")
print(result.stdout)
if result.stderr:
    print(result.stderr)
sys.exit(result.returncode)
