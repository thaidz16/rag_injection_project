{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = with pkgs; [
    python311
    python311Packages.pip
    python311Packages.virtualenv
    stdenv.cc.cc.lib
    zlib
    ninja
    meson
    gcc
    sqlite  
  ];
  shellHook = ''
    export LD_LIBRARY_PATH=${pkgs.lib.makeLibraryPath [
      pkgs.stdenv.cc.cc.lib
      pkgs.zlib
      pkgs.sqlite
    ]}:$LD_LIBRARY_PATH
    echo "🛡️ Nix-shell cho RAG Project đã sẵn sàng!"
  '';
}