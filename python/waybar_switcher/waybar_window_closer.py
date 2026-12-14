import subprocess
import json
from pathlib import Path
import time

waybar_state_json = Path(
"/home/ranger/ranger097_nixos_dotfiles/python/waybar_switcher/button_state.json"
)

while True:
    time.sleep(2)
    niri_windows = subprocess.run(
        ["niri","msg","-j", "windows"],
        capture_output=True,
        text=True
    ).stdout

    niri_open_windows = json.loads(niri_windows)

    niri_json_data = [{
    "title"  : window.get("title"),
    "app_id" : window.get("app_id"),
    "pid"    : window.get("pid"),
    "id"     : window.get("id")
    }
    for window in niri_open_windows
    ]

    app_ids = [line["app_id"] for line in niri_json_data]
    app_titles = [line["title"] for line in niri_json_data]

    if waybar_state_json.exists():
        with open(waybar_state_json, "r") as f:
            state = json.load(f)
    else:
        state = {}
    
    if state.get("wifi") == "active":
        if "nm-connection-editor" not in app_ids:
            with open(waybar_state_json, "w") as f:
                state["wifi"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("power") == "active":
        if "wlogout" not in app_ids:
            with open(waybar_state_json, "w") as f:
                state["power"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("blueman") == "active":
        if "blueman-manager" not in app_ids:
            with open(waybar_state_json, "w") as f:
                state["blueman"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("ram") == "active":
        if "btop" not in app_titles:
            with open(waybar_state_json, "w") as f:
                state["ram"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("cpu") == "active":
        if "htop" not in app_titles:
            with open(waybar_state_json, "w") as f:
                state["cpu"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("volume") == "active":
        if "org.pulseaudio.pavucontrol" not in app_ids:
            with open(waybar_state_json, "w") as f:
                state["volume"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("clock") == "active":
        if "peaclock" not in app_titles:
            with open(waybar_state_json, "w") as f:
                state["clock"] = "inactive"
                json.dump(state, f, indent=2)

    if state.get("battery") == "active":
        if "battery" not in app_ids:
            with open(waybar_state_json, "w") as f:
                state["wifi"] = "inactive"
                json.dump(state, f, indent=2)




