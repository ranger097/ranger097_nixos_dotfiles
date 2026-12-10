{ config, pkgs, inputs, ... }:{

programs.direnv = {
enable = true;
silent = true;
nix-direnv.enable = true; };
#nixpkgs.config.android_sdk.accept_license = true;

environment.systemPackages = with pkgs; [
qtcreator
wget
git
lsd
dtrx
blender
nmap
#android-studio-tools
#android-studio-full
sqlmap
hping
maven
gradle
live-server
vite
nodejs_latest
maven
spring-boot-cli
openjdk
jdk17
mariadb
postgresql
electron
fuzzel

];
}
