{
  description = "Hippo-9 Python/PyTorch CUDA dev shell";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";

      pkgs = import nixpkgs {
        inherit system;
        config.allowUnfree = true;
      };

      nixRuntimeLibs = pkgs.lib.makeLibraryPath [
        pkgs.stdenv.cc.cc.lib
        pkgs.zlib
        pkgs.libffi
        pkgs.openssl
        pkgs.ncurses
      ];

      hostDriverLibs = pkgs.lib.concatStringsSep ":" [
        "/usr/lib64"
        "/usr/lib"
      ];

      cudaLibraryPath = pkgs.lib.concatStringsSep ":" [
        nixRuntimeLibs
        hostDriverLibs
      ];

      cudaPython = pkgs.symlinkJoin {
        name = "python312-cuda";
        paths = [ pkgs.python312 ];
        nativeBuildInputs = [ pkgs.makeWrapper ];
        postBuild = ''
          wrapProgram $out/bin/python \
            --prefix LD_LIBRARY_PATH : ${cudaLibraryPath}
          wrapProgram $out/bin/python3 \
            --prefix LD_LIBRARY_PATH : ${cudaLibraryPath}
          wrapProgram $out/bin/python3.12 \
            --prefix LD_LIBRARY_PATH : ${cudaLibraryPath}
        '';
      };
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = [
          cudaPython
          pkgs.uv

          pkgs.git
          pkgs.gcc
          pkgs.pkg-config

          pkgs.ruff
          pkgs.pyright
        ];

        shellHook = ''
          echo "Hippo-9 dev shell"
          echo "Python: $(python --version)"
        '';
      };
    };
}
