#!/usr/bin/env python3
import json
import sys
import os
import subprocess

button_state_file = "/home/ranger/ranger097_nixos_dotfiles/python/waybar_switcher/button_state.json"

buttons = {
    "power" : {
        "signal" : 1,
        "inactive" : { "text": "power", "class" : "inactive"},
        "active" : { "text": "power", "class" : "active"}
     },
    "wifi" : {
        "signal" : 2,
        "inactive" : { "text": "wifi", "class" : "inactive"},
        "active" : { "text": "wifi", "class" : "active"}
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
        "inactive" : { "text": "ram", "class" : "inactive"},
        "active" : { "text": "ram", "class" : "active"}
    },
    "volume" : {
        "signal" : 6,
        "inactive" : { "text": "volume", "class" : "inactive"},
        "active" : { "text": "volume", "class" : "active"}
    },
    "clock" : {
        "signal" : 7,
        "inactive" : { "text": "clock", "class" : "inactive"},
        "active" : { "text": "clock", "class" : "active"}
    },
    "battery" : {
        "signal" : 8,
        "inactive" : { "text": "battery", "class" : "inactive"},
        "active" : { "text": "battery", "class" : "active"}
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


