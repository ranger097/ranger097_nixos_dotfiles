#!/usr/bin/env python3
import json
import sys
import os
import subprocess
import time
import psutil
import shlex
import signal

button_state_file = "/home/ranger/ranger097_nixos_dotfiles/python/waybar_switcher/button_state.json"
process_id_file = "/tmp/waybar_button_pids.json"

def load_json(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f)


state = load_json(button_state_file)
pids = load_json(process_id_file)

def get_wifi():
    wifi_arr = []
    wifi = subprocess.run(["nmcli"],capture_output=True, text=True).stdout
    for line in wifi.split("\n"):
        wifi_arr.append(line)
    for line in wifi_arr:
        if "wlp0s20f3: connected to" in line:
            return "󰤨  Connected"
    return "󰤯  Disconnected"

wifi_button_text = get_wifi()

def get_time():
    return time.strftime("%I:%M:%S %p")

time_button_text = get_time()

def get_battery():
    if os.path.exists("/sys/class/power_supply/BAT0"):
        battery_file = "/sys/class/power_supply/BAT0/capacity"
        with open(battery_file, "r") as f:
            return f.read().strip()
battery_capacity = get_battery()

def get_volume():
    return subprocess.run(["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"],capture_output=True, text=True)

volume_button_text = float(get_volume().stdout.strip().replace("Volume: ","").replace("\n","")) * 100

def get_ram():
    ram_file = "/proc/meminfo"
    mem_arr = []
    new_arr = []
    with open( ram_file, "r" ) as f:
        for line in f:
            mem_arr.append(line)
        memory_total = mem_arr[0].replace("MemTotal:", "").replace("kB", "")
        memory_free = mem_arr[1].replace("MemFree:", "").replace("kB", "")
        used_memory = int(memory_total.strip()) - int(memory_free.strip())
        pct = (used_memory / int(memory_total.strip())) * 100
    return f"{pct:.2f}"
ram = get_ram()


def get_cpu():
    return psutil.cpu_percent(interval=1)

cpu = get_cpu()

def get_bluetooth():
    blue_arr = []
    if subprocess.run(["bluetoothctl", "info"], capture_output=True, text=True).returncode == 0:
        bluetooth = subprocess.run(["bluetoothctl", "info"], capture_output=True, text=True)
        for line in bluetooth.stdout.splitlines():
            blue_arr.append(line)

        if blue_arr[9].replace("Connected: ", "").strip() == "yes":
            return f"󰂱 {blue_arr[1].replace("Name: ", "").strip()}"
    else:
        return "󰂲 Disconnected"

bluetooth_button_text = get_bluetooth()

buttons = {
    "power" : {
        "signal" : 1,
        "inactive" : { "text": "⏻  Shutdown", "class" : "inactive", "script" : "wlogout"},
        "active" : { "text": "⏻  Shutdown", "class" : "active"},
     },
    "wifi" : {
        "signal" : 2,
        "inactive" : { "text": f"{wifi_button_text}", "class" : "inactive", "script" : "nm-connection-editor"},
        "active" : { "text": f"{wifi_button_text}", "class" : "active"}
    },
    "blueman" : {
        "signal" : 3,
        "inactive" : { "text": f"{bluetooth_button_text}", "class" : "inactive", "script": "blueman-manager"},
        "active" : { "text": f"{bluetooth_button_text}", "class" : "active"}
    },
    "cpu" : {
        "signal" : 4,
        "inactive" : { "text": f"  CPU {cpu}%", "class" : "inactive", "script": "ghostty -e htop"},
        "active" : { "text": f"  CPU {cpu}%", "class" : "active"}
    },
    "ram" : {
        "signal" : 5,
        "inactive" : { "text": f"  RAM {ram}%", "class" : "inactive", "script": "ghostty -e btop"},
        "active" : { "text": f"  RAM {ram}%", "class" : "active"}
    },
    "volume" : {
        "signal" : 6,
        "inactive" : { "text": f"  {volume_button_text:g}%", "class" : "inactive", "script": "pavucontrol"},
        "active" : { "text": f"  {volume_button_text:g}%", "class" : "active"}
    },
    "clock" : {
        "signal" : 7,
        "inactive" : { "text": f" {time_button_text}", "class" : "inactive", "script": "ghostty -e peaclock"},
        "active" : { "text": f" {time_button_text}", "class" : "active"}
    },
    "battery" : {
        "signal" : 8,
        "inactive" : { "text": f"󱊣 {battery_capacity}%", "class" : "inactive"},
        "active" : { "text": f"󱊣 {battery_capacity}%", "class" : "active"}
    }
}



if os.path.exists(button_state_file):
    with open( button_state_file, "r" ) as f:
        state = json.load(f)
else:
    state = {}  


if len(sys.argv) <3 or sys.argv[1] not in buttons:
    sys.exit(1)

button_name = sys.argv[1]
action = sys.argv[2] 
current_state = state.get(button_name, "inactive")

if action == "toggle":
    state[button_name] = "active" if current_state == "inactive" else "inactive"
    with open(button_state_file, "w") as f:
        json.dump(state, f)
    
    sig = buttons[button_name]["signal"]
    subprocess.run(["pkill", f"-RTMIN+{sig}", "waybar"], check=False)

    scripts = buttons[button_name]["inactive"]["script"]
    if current_state == "inactive":
        proc = subprocess.Popen(shlex.split(scripts),
                start_new_session=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,)
        pids[button_name] = proc.pid
        save_json(process_id_file, pids)
    else:
        subprocess.run([], shell=True)
        pid = pids.pop(button_name, None)
        save_json(process_id_file, pids)
        if pid:
            try:
                os.killpg(os.getpgid(pid), signal.SIGTERM)
            except ProcessLookupError:
                    pass
        
else:
    print(json.dumps(buttons[button_name][current_state]), flush=True)



#while True:
#    time.sleep(10)
#    break
