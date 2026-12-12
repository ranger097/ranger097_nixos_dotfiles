{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
packages = with pkgs; [
(python3.withPackages (pyPkgs: with pyPkgs; [

]))

python


];


shellHook = ''
echo "rangers default developer environment"


'';



}
