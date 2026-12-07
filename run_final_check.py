import subprocess
import sys

result = subprocess.run([sys.executable, "check.py"], capture_output=True, text=True, cwd=r"c:\Users\hp\Workspaces\FinnacleDesk")
output = result.stdout + result.stderr
print(output)

# Also save to file
with open("check_output.txt", "w") as f:
    f.write(output)

sys.exit(result.returncode)
