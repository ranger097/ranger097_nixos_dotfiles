import json
import subprocess
import shlex





niri_msg_windows = "niri msg -j windows"
processes = []
results = subprocess.run(shlex.split(niri_msg_windows),capture_output=True, check=True).stdout
niri_windows = json.loads(results)

for window in niri_windows:
    #window_pid = window['pid']

    processes.append({
            "pid"  : window.get("pid"),
            "id"   : window.get("id"),
            "title": window.get("title"),
            "name" : window.get("name")
            })

print(json.dumps(processes, indent=2))
