{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
packages = with pkgs; [
go
gopls
delve

];


shellHook = ''
echo "rangers default developer environment"
'';



}
