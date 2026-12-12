import json
import subprocess
import shlex
import time
import os

niri_msg_windows = "niri msg -j windows"
niri_msg_layers = "niri msg -j layers"
niri_first_column = "niri msg action focus-column-first"
open_ghostty = "ghostty"
run_awww_daemon = "awww-daemon"
run_awww_daemon_backdrop = "awww-daemon --namespace backdrop"
open_firefox_with_tabs = (
"firefox"
" --new-tab https://www.youtube.com"
" --new-tab https://www.wgu.edu"
" --new-tab https://www.github.com"
)
open_steam = "steam"

layers = subprocess.run(shlex.split(niri_msg_layers),capture_output=True, check=True).stdout
windows = subprocess.run(shlex.split(niri_msg_windows),capture_output=True, check=True).stdout

ghostty_id = "com.mitchellh.ghostty"
firefox_id = "firefox"
steam_id = "steam"
awww_daemon_namespace = "awww-daemon"
awww_backdrop_daemon_namespace = "awww-daemonbackdrop"

niri_window_processes = []
niri_layer_processes = []
niri_window_app_id = []
niri_layers_name = []

niri_windows = json.loads(windows)
niri_layers = json.loads(layers)

for layer in niri_layers:
    niri_layer_processes.append({
        "namespace" : layer.get("namespace")
        })

for window in niri_windows:
    niri_window_processes.append({
            "app_id" : window.get("app_id"),
            "pid"    : window.get("pid"),
            "id"     : window.get("id"),
            "title"  : window.get("title"),
            "name"   : window.get("name")
            })

for process in niri_window_processes:
    niri_window_app_id.append(process["app_id"])

for layer in niri_layer_processes:
    niri_layers_name.append(layer["namespace"])


def launch( command, timer=0.5, env=None ):
    apps = subprocess.Popen(
    shlex.split(command),
    text=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    env=env,
    )
    time.sleep(timer)
    return apps


awww_daemon = launch(run_awww_daemon)
awww_daemon_backdrop = launch(run_awww_daemon_backdrop)
print(awww_daemon.poll())
print(awww_daemon_backdrop.poll())

if awww_daemon.poll() is None and awww_daemon_backdrop.poll() is None:
    ghostty = launch(open_ghostty)
    print(ghostty.poll())

    if ghostty.poll() in (None,0):
        firefox = launch(open_firefox_with_tabs)
        print(firefox.poll())

        if firefox.poll() in (None,0):
            steam_env = os.environ.copy()
            steam_env["DISPLAY"] = ":0"
            steam = launch(open_steam, env=steam_env)
            print(steam.poll())

            if steam.poll() in (None,0):
                niri = launch(niri_first_column)
                print("done")


#print(json.dumps(niri_window_processes, indent=2))
#print(niri_window_app_id)
#print(niri_layers_name)
