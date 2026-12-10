import subprocess, sys, time, os
subprocess.Popen([sys.executable, "run_servers.py"])
time.sleep(5)
os.execv(sys.executable, [sys.executable, "backend/main.py"])
