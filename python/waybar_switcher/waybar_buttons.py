#!/usr/bin/env python3
import json
import sys
import os
import subprocess
import time

button_state_file = "/home/ranger/ranger097_nixos_dotfiles/python/waybar_switcher/button_state.json"

wifi = subprocess.run(["nmcli"],capture_output=True, text=True)
wifi_is_connected = wifi.returncode
wifi_button_text = ""
if wifi_is_connected == 0:
    wifi_button_text = "󰤨  connected"
else:
    wifi_button_text = "󰤯  disconnected"

def get_time():
    return time.strftime("%I:%M:%S %p")

time_button_text = get_time()

if os.path.exists("/sys/class/power_supply/BAT0"):
    battery_file = "/sys/class/power_supply/BAT0/capacity"
    with open(battery_file, "r") as f:
        battery_capacity = f.read().strip()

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

buttons = {
    "power" : {
        "signal" : 1,
        "inactive" : { "text": "power", "class" : "inactive"},
        "active" : { "text": "power", "class" : "active"}
     },
    "wifi" : {
        "signal" : 2,
        "inactive" : { "text": f"{wifi_button_text}", "class" : "inactive"},
        "active" : { "text": f"{wifi_button_text}", "class" : "active"}
    },
    "blueman" : {
        "signal" : 3,
        "inactive" : { "text": "bluetooth", "class" : "inactive"},
        "active" : { "text": "bluetooth", "class" : "active"}
    },
    "cpu" : {
        "signal" : 4,
        "inactive" : { "text": "cpu", "class" : "inactive"},
        "active" : { "text": "cpu", "class" : "active"}
    },
    "ram" : {
        "signal" : 5,
        "inactive" : { "text": f"󰍛 {ram}%", "class" : "inactive"},
        "active" : { "text": f"󰍛 {ram}%", "class" : "active"}
    },
    "volume" : {
        "signal" : 6,
        "inactive" : { "text": f"  {volume_button_text:g}%", "class" : "inactive"},
        "active" : { "text": f"  {volume_button_text:g}%", "class" : "active"}
    },
    "clock" : {
        "signal" : 7,
        "inactive" : { "text": f" {time_button_text}", "class" : "inactive"},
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
else:
    print(json.dumps(buttons[button_name][current_state]), flush=True)


