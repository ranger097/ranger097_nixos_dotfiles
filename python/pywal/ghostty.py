pywal_ghostty_colors = "/home/ranger/.cache/wal/colors"
ghostty_colors_config = "/home/ranger/ranger097_nixos_dotfiles/ghostty/ghostty.conf"

new_colors = []

with open( pywal_ghostty_colors, "r") as f:
    for lines in f:
        new_colors.append(lines.strip())

black = "#000000"
color0 = f"{new_colors[0]}"
color1 = f"{new_colors[1]}"
color2 = f"{new_colors[2]}"
color3 = f"{new_colors[3]}"
color4 = f"{new_colors[4]}"
color5 = f"{new_colors[5]}"
color6 = f"{new_colors[6]}"
color7 = f"{new_colors[7]}"
color8 = f"{new_colors[8]}"
color9 = f"{new_colors[9]}"
color10 = f"{new_colors[10]}"
color11 = f"{new_colors[11]}"
color12 = f"{new_colors[12]}"
color13 = f"{new_colors[13]}"
color14 = f"{new_colors[14]}"
color15 = f"{new_colors[15]}"


print(len(new_colors))

with open( ghostty_colors_config, "w") as f:
    f.writelines(f"background = {black} \n")
    f.writelines(f"foreground = {color6} \n")
    f.writelines(f"cursor-color = {color6} \n")
    f.writelines(f"selection-background = {color5} \n")
    f.writelines(f"selection-foreground = {color7} \n")
    f.writelines(f"palette = 0={black} \n")
    f.writelines(f"palette = 1={color1} \n")
    f.writelines(f"palette = 2={color2} \n")
    f.writelines(f"palette = 3={color3} \n")
    f.writelines(f"palette = 4={color4} \n")
    f.writelines(f"palette = 5={color5} \n")
    f.writelines(f"palette = 6={color6} \n")
    f.writelines(f"palette = 7={color7} \n")
    f.writelines(f"palette = 8={color8} \n")
    f.writelines(f"palette = 9={color9} \n")
    f.writelines(f"palette = 10={color10} \n")
    f.writelines(f"palette = 11={color11} \n")
    f.writelines(f"palette = 12={color12} \n")
    f.writelines(f"palette = 13={color13} \n")
    f.writelines(f"palette = 14={color14} \n")
    f.writelines(f"palette = 15={color15} \n")
