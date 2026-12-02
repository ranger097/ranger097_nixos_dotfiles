pywal_hex_colors = "/home/ranger/.cache/wal/colors-rgb"
niri_colors_config = "/home/ranger/ranger097_nixos_dotfiles/niri/colors.kdl"
gradient = True

new_colors = []

with open( pywal_hex_colors, "r") as f:
    for lines in f:
        new_colors.append(lines.strip())

color0 = f"rgb({new_colors[0]})"
color1 = f"rgb({new_colors[1]})"
color2 = f"rgb({new_colors[2]})"
color3 = f"rgb({new_colors[3]})"
color4 = f"rgb({new_colors[4]})"
color5 = f"rgb({new_colors[5]})"
color6 = f"rgb({new_colors[6]})"
color7 = f"rgb({new_colors[7]})"
color8 = f"rgb({new_colors[8]})"
color9 = f"rgb({new_colors[9]})"
color10 = f"rgb({new_colors[10]})"
color11 = f"rgb({new_colors[11]})"
color12 = f"rgb({new_colors[12]})"
color13 = f"rgb({new_colors[13]})"
color14 = f"rgb({new_colors[14]})"
color15 = f"rgb({new_colors[15]})"


print(len(new_colors))

with open( niri_colors_config, "w") as f:
    f.writelines("layout { \n")
    f.writelines("  border { \n")
    f.writelines("  on \n")
    f.writelines("  width 2 \n")
    if gradient:
        f.writelines(f'     active-gradient from="{color13}" to="{color10}" angle=45 relative-to="workspace-view" \n')
        f.writelines(f'     inactive-gradient from="{color13}" to="{color10}" angle=45 relative-to="workspace-view" in="srgb-linear" \n')
    else:
        f.writelines(f'     active-color "{color6}" \n')
        f.writelines(f'     inactive-color "{color9}" \n')
    f.writelines("      } \n} \n")

