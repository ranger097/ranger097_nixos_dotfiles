{ config, pkgs, osConfig, inputs, lib, ... }:

let
  myCursor = pkgs.runCommand "local-cursor" {} ''
    mkdir -p $out/share/icons/Pokemon
    cp -r ${./icons/Pokemon}/* $out/share/icons/Pokemon/ 
  '';
in

{

  home.sessionVariables = {
    MOZ_ENABLE_WAYLAND = "1";
  };

  # Home Profile Parameters
  home.username = "ranger";
  home.homeDirectory = "/home/ranger";
  home.stateVersion = "26.05"; 

  # Cursor Config
  home.pointerCursor = {
    enable = true;
    package = myCursor;
    name = "Pokemon";
    size = 48;
    gtk.enable = true;
    x11.enable = true;
  };
 
  home.file = {
    ".config/hypr/hypridle.conf".source = ./hypr/hypridle.conf;
    ".config/hypr/hyprlock.conf".source = ./hypr/hyprlock.conf;
    ".config/hypr/hyprsunset.conf".source = ./hypr/hyprsunset.conf;
    ".config/waybar".source = ./waybar; 
    ".config/alacritty".source = ./alacritty;
    ".config/walker".source = ./walker; 
    ".config/wlogout".source = ./wlogout;
    ".config/ghostty/config".source = ./ghostty/config;
    ".config/niri/config.kdl".source = ./niri/config.kdl;
    ".config/hypr/hyprland.conf".source = ./hypr/hyprland.conf;
    ".config/rofi/config.rasi".source = ./rofi/config.rasi;
  };


programs.ghostty.enable = true;
programs.ghostty.settings = {};

programs.firefox = {
enable = true;
profiles.ranger = {
isDefault = true;
settings = {
      "browser.startup.homepage" = "https://ranger097.github.io/bookmarks/";
      "layout.css.prefers-color-scheme.content-override" = 0;
      "extensions.activeThemeID" = "firefox-compact-dark@mozilla.org";
    };

extensions.packages = with pkgs.nur.repos.rycee.firefox-addons; [
        ublock-origin
        bitwarden
        multi-account-containers
      ];

userChrome = "
* {
color: #b3b3b3 !important;
opacity: 1 !important;
outline: none !important;
}

.tab-content {
  color: grey;
  position: relative;
  padding: 0 var(--tab-padding-inline);
  background-color: black;
}

.tabbrowser-tab {
  --tab-label-mask-size: 1em;
  appearance: none;
  background-color: black;
  color: inherit;
  color-scheme: unset;
  border-radius: 0;
  border-width: 0;
  margin: 0;
  padding: 0 var(--tab-margin-overflow-clip);
  align-items: stretch;
  justify-content: flex-start;
  overflow: clip;
  overflow-clip-margin: var(--tab-margin-overflow-clip);
}

#tabs-newtab-button, #vertical-tabs-newtab-button, #TabsToolbar #new-tab-button {
  list-style-image: url(chrome://global/skin/icons/plus.svg);
  background-color: black;
}

#TabsToolbar, #nav-bar {
  --toolbar-edge-padding: 4px;
  background-color: black;
}

slot {
  display: flex;
  flex: 1 0 0;
  flex-direction: inherit;
  background-color: black !important;
}

toolbarspring {
  flex: 1;
  min-width: 28px;
  max-width: 112px;
  background-color: black !important;
}

#alltabs-button {
  background-color: black !important;
}

.titlebar-close {
  --titlebar-button-position: env(-moz-gtk-csd-close-button-position);
  background-color: black !important;
}

#nav-bar-customization-target {
  min-width: 0;
  background-color: black !important;
}

#PanelUI-menu-button {
  background-color: black !important;
}

.browser-titlebar {
  :root[customtitlebar] & {
    &:-moz-window-inactive {
      opacity: 1.0;
      background-color: black !important;
    }
  }
}

.buttons-wrapper {
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
  justify-content: space-between;
  min-height: calc(var(--button-min-height) + (var(--space-small) * 2));
  overflow: clip;
  overflow-clip-margin: var(--focus-ring-clip-margin);
  background-color: black !important;
}

  #browser {
    background-color: var(--toolbar-background-color);
    color: var(--toolbar-text-color);
    border: 6px solid black !important;
  }

.browserSidebarContainer {
  position: absolute;
  inset: 0;
  anchor-scope: --browser-with-dialog;
  background-color: black !important;
}

.urlbar-input-container {
  #urlbar > & {
    column-gap: var(--urlbar-component-gap);
    background-color: black !important;
  }
}

.urlbar, .urlbar-input-container, .urlbarView {
  position: relative;
  background-color: black !important;
}



";
userContent = "
@-moz-document domain('youtube.com') {
* {
font-family: Maple Mono NF CN Regular;
}

ytd-topbar-logo-renderer {
  display: -moz-box;
  display: none;
  -moz-box-orient: horizontal;
  -moz-box-direction: normal;
  flex-direction: row;
}

.ytp-delhi-modern .ytp-chrome-controls .ytp-right-controls {
  padding: 0 4px;
  z-index: 59;
  backdrop-filter: blur(20px);
}

.ytp-delhi-modern .ytp-chapter-title.ytp-button {
  -webkit-backdrop-filter: var(--yt-frosted-glass-backdrop-filter-override,blur(16px));
  backdrop-filter: var(--yt-frosted-glass-backdrop-filter-override,blur(16px));
  background: var(--yt-sys-color-baseline--overlay-background-medium-light,rgba(0,0,0,.3));
  text-shadow: 0 0 2px #000;
  backdrop-filter: blur(20px);
}

.ytp-chrome-controls .ytp-button:not([aria-disabled='true']):not([disabled]):hover, .ytp-chrome-controls .ytp-button[aria-expanded='true'], .ytp-chrome-controls .ytp-button[aria-pressed='true'], .ytp-chrome-top .ytp-button:hover, .ytp-replay-button:hover {
  opacity: 1;
  -webkit-transition: opacity .1s cubic-bezier(0,0,.2,1);
  transition: opacity .1s cubic-bezier(0,0,.2,1);
  backdrop-filter: blur(20px);
  border-radius: 100px;
}



.ytp-delhi-modern .ytp-time-wrapper:not(.ytp-miniplayer-ui *) {
  min-width: 0;
  position: relative;
  display: inline-block;
  height: var(--yt-delhi-pill-height,48px);
  border-radius: 28px;
  padding: 0 16px;
  -webkit-backdrop-filter: var(--yt-frosted-glass-backdrop-filter-override,blur(16px));
  backdrop-filter: var(--yt-frosted-glass-backdrop-filter-override,blur(16px));
  background: var(--yt-sys-color-baseline--overlay-background-medium-light,rgba(0,0,0,.3));
  text-shadow: 0 0 2px #000;
  backdrop-filter: blur(20px);
}


.ytwTopBannerImageTextIconButtonedLayoutViewModelHost {
  --yt-ad-banner-aspect-ratio: 402/80;
  margin-bottom: 8px;
  overflow: hidden;
  border-radius: 12px;
  border: 1px solid var(--tf3fc855af2285f5f);
  max-width: var(--ytd-watch-flexy-sidebar-width,402px);
  cursor: pointer;
  display: none !important;
  position: relative;
}


  ytd-app {
  --app-drawer-width: 240px;
  --ytd-persistent-guide-width: 240px;
  --ytd-permission-role-bottom-bar-height: 30px;
  --ytd-mini-guide-width: 72px;
  --app-drawer-content-container-background-color: #000000 !important;
  --ytd-masthead-height-accounting-for-hidden: var( --ytd-masthead-height-absolute,var(--ytd-toolbar-height) );
  background: #000000 !important;
  display: block;
  left: 0;
  min-height: 100%;
  position: absolute;
  right: 0;
  top: 0;
  scrollbar-color: var(--t4a6da19e16bf221a) transparent;
}
}




";
extensions.force = true;
bookmarks = {
force = true;
settings = [
{
name = "RuneStone Python DSA";
url = "https://runestone.academy/ns/books/published/pythonds3/index.html";
}

];
};
};
};

programs.quickshell = {
  enable = true;
  systemd.enable = true;
};



programs.discord = {
enable = true;
configName = "discord";
};

programs.rofi = {
enable = true;
plugins = with pkgs; [
rofi-calc
rofi-file-browser
rofi-games
];
};

wayland.windowManager.hyprland = {
enable = false;
configType = "hyprlang";
systemd.enable = false;
extraConfig = ''
monitor = ${ if osConfig.networking.hostName == "jirachi"
	     then "eDP-1, 3840x2400@59.99400, 0x0, 3"
             else "eDP-1, 1920x1080@60.054, 0x0, 1"}
'';  
};

  # Let Home Manager manage itself
  programs.home-manager.enable = true;
}
