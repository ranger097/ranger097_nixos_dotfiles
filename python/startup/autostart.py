import json
import subprocess
import shlex
import time
import os

dotfiles_dir = "/home/ranger/ranger097_nixos_dotfiles"
toggle_file = f"{dotfiles_dir}/python/theme_switcher/toggle.txt"
wallpaper_directory = f"{dotfiles_dir}/wallpapers/wallpapers"
wallpaper_list = os.listdir(wallpaper_directory)
num_of_wallpapers = len(wallpaper_list)

waybar_daemon = "python3 /home/ranger/ranger097_nixos_dotfiles/python/waybar_switcher/waybar_window_closer.py"




with open(toggle_file, 'r') as f:
    x = int(f.readline().strip())

cat_string_file = f"{wallpaper_directory}/{wallpaper_list[x]}"

kdl = f"python {dotfiles_dir}/python/pywal/kdl.py"
awww = ( 
f"awww img {cat_string_file}"
" --transition-type grow"
" --transition-step 90"
" --transition-fps 50"
)
niri_bottom_waybar = ( 
"waybar -c /home/ranger/ranger097_nixos_dotfiles/waybar/niri_bottom.jsonc -s " 
"/home/ranger/ranger097_nixos_dotfiles/waybar/niri_bottom.css"
)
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
mako_notifications = "makoctl list -j"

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
mako_list = []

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
    start_new_session=True,
    )
    time.sleep(timer)
    return apps

successful_notification_counter = 0
failed_notification_counter = 0

def notify(string):
    return subprocess.Popen(["notify-send",string])

def dismiss_notification():
    return subprocess.Popen(["makoctl","dismiss"])

for i in range(10):
    waybar = launch(niri_bottom_waybar)
    if waybar.poll() in (None,0):
        successful_notification_counter += 1
        notify(" waybar successful")
        break
    else:
        if i == 9:
            notify(" waybar failed")
            failed_notification_counter += 1

for i in range(10):
    waybar_d = launch(waybar_daemon)
    if waybar_d.poll() in (None,0):
        successful_notification_counter += 1
        notify(" waybar daemon successful")
        break
    else:
        if i == 9:
            notify(" waybar daemon failed")
            failed_notification_counter += 1

for i in range(10):
    awww_daemon = launch(run_awww_daemon)
    awww_daemon_backdrop = launch(run_awww_daemon_backdrop)
    if awww_daemon.poll() is None and awww_daemon_backdrop.poll() is None:
        successful_notification_counter += 1
        notify(" awww-daemon successful")
        break
    else:
        if i == 9:
            notify(" awww-daemon failed")
            failed_notification_counter += 1

for i in range(10):
    awww_wallpaper = launch(awww)
    if awww_wallpaper.poll() in (None,0):
        successful_notification_counter += 1
        notify(" awww wallpaper successful")
        break
    else:
        if i == 9:
            notify(" awww wallpaper failed")
            failed_notification_counter += 1

for i in range(10):
    run_kdl = launch(kdl)
    if run_kdl.poll() in (None,0):
        successful_notification_counter += 1
        notify(" niri kdl script successful")
        break
    else:
        if i == 9:
            notify(" niri kdl script failed")
            failed_notification_counter += 1
    
for i in range(10):
    ghostty = launch(open_ghostty)
    if ghostty.poll() in (None,0):
        successful_notification_counter += 1
        notify(" ghostty successful")
        break
    else:
        if i == 9:
            notify(" ghostty failed")
            failed_notification_counter += 1
        
for i in range(10):
    firefox = launch(open_firefox_with_tabs)
    if firefox.poll() in (None,0):
        successful_notification_counter += 1
        notify(" firefox successful")
        break
    else:
        if i == 9:
            notify(" firefox failed")
            failed_notification_counter += 1

for i in range(30):
    if os.path.exists("/tmp/.X11-unix/X0"):
        steam_env = os.environ.copy()
        steam_env["DISPLAY"] = ":0"
        steam = launch(open_steam, timer=1.0, env=steam_env)
        if steam.poll() in (None,0):
            successful_notification_counter += 1
            notify(" steam successful")
            time.sleep(3)
            break
        else:
            if i == 9:
                notify(" steam failed")
                time.sleep(3)
                failed_notification_counter += 1

notifications = subprocess.run(shlex.split(mako_notifications),capture_output=True, check=True).stdout
mako_notes = json.loads(notifications)

for note in mako_notes:
    mako_list.append({
    "id" : note.get("id")
    })

for note in reversed(mako_list):
    time.sleep(1)
    subprocess.Popen(["makoctl", "dismiss", "-n", str(note["id"])])

#print(json.dumps(niri_window_processes, indent=2))
#print(niri_window_app_id)
#print(niri_layers_name)
