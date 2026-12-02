import os
import subprocess

dotfiles_dir = "/home/ranger/ranger097_nixos_dotfiles"
toggle_file = "/home/ranger/ranger097_nixos_dotfiles/python/theme_switcher/toggle.txt"
wallpaper_directory = "/home/ranger/ranger097_nixos_dotfiles/wallpapers/wallpapers"
wallpaper_list = os.listdir(wallpaper_directory)
num_of_wallpapers = len(wallpaper_list)

with open(toggle_file, 'r') as f:
    x = int(f.readline().strip())

cat_string_file = f"{wallpaper_directory}/{wallpaper_list[x]}"
#subprocess.run(["wal", "-i", cat_string_file])
subprocess.run(["python","/home/ranger/ranger097_nixos_dotfiles/python/pywal/kdl.py"])
subprocess.run([
"awww", "img", cat_string_file,
"--transition-type", "grow",
"--transition-step", "90",
"--transition-fps", "50"
])


