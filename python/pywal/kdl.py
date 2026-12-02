pywal_hex_colors = "/home/ranger/.cache/wal/colors-rgb"
niri_border_colors = "/home/ranger/ranger097_nixos_dotfiles/waybar/colors-rgba.css"

new_colors = []

with open( pywal_rgb_colors, "r") as f:
    x = 0
    for lines in f:
        if x == 0:
            new_colors.append(f"@define-color color{x} rgba({lines.strip()},1);\n")
        else:
            new_colors.append(f"@define-color color{x} rgba({lines.strip()},1.0);\n")

        x += 1

with open( pywal_rgba_colors, "w") as f:
    f.writelines(new_colors)
