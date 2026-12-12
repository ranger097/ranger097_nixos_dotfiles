#!/usr/bin/env bash

apps() {

if systemctl --user import-environment WAYLAND_DISPLAY XDG_CURRENT_DESKTOP 2>/dev/null || true ;then
  awww-daemon &
  awww-daemon --namespace backdrop &
fi

if xwayland-satellite ;then
  env DISPLAY="${DISPLAY:-:0}" steam &
fi

if ghostty ;then
   firefox \
    --new-tab "https://www.youtube.com" \
    --new-tab "https://www.wgu.edu" \
    --new-tab "https://www.github.com" &
fi
  }

if apps ;then
  niri msg action focus-column-first
fi

