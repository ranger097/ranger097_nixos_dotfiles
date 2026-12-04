import subprocess
import os
import shlex

music_folder = "/home/ranger/Music/"
music_arr = []
music_script = "yt-dlp -x --audio-format mp3 --audio-quality 0 --cookies-from-browser firefox --embed-metadata --embed-thumbnail --add-metadata --batch-file"

if os.path.exists(music_folder):
    os.chdir(music_folder)
    text_files = subprocess.run(["find", music_folder, "-name", "*.txt"], capture_output=True, text=True).stdout.splitlines()


    for file in text_files:
        subprocess.run(shlex.split(music_script) + [file], check=True)

    for file in text_files:
        os.remove(file)

    copies = subprocess.run(["find", music_folder, "-iname", r"*\[???????????\].mp3"],capture_output=True, text=True).stdout
    for file in copies.splitlines():
        os.remove(file)
    
    

    
    

        
