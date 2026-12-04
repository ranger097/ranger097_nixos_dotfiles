import subprocess
import shlex
import time

rofi_command = "rofi -show drun"
rofi_close_command = "killall rofi"
pgrep_command = "pgrep -x rofi"

is_running = subprocess.run(shlex.split(pgrep_command)).returncode == 0

if is_running:
    subprocess.run(shlex.split(rofi_close_command))
else:
    proc = subprocess.Popen(shlex.split(rofi_command))
    time.sleep(10)
    proc.terminate()


