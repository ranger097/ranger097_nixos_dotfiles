{ config, pkgs, inputs, ... }:{
environment.systemPackages = with pkgs; [
(python3.withPackages (ps: [ 
ps.psutil 
ps.pyside6
]))
];
}
