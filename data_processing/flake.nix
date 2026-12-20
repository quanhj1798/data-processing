{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";
  };
  outputs = {
    self,
    nixpkgs,
  }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      pythonEnv = (
        pkgs.python312.override {
          packageOverrides = final: prev: {
            lmfitxps = final.buildPythonPackage rec {
              pname = "lmfitxps";
              version = "4.2.0";
              pyproject = true;
              src = pkgs.fetchFromGitHub {
                owner = "Julian-Hochhaus";
                repo = "lmfitxps";
                tag = version;
                hash = "sha256-SWtIbqZLTqFzAsizbrE00L11/SxRMKMQhTvyIJ26TRk=";
              };
              build-system = [
                final.setuptools
                final.wheel
              ];
              dependencies = [
                final.scipy
                final.numpy
                final.lmfit
              ];
              pythonImportsCheck = [
                "lmfitxps"
                "lmfitxps.models"
              ];
            };
          };
        }
      ).withPackages (ps: with ps; [
        numpy
        pandas
        lmfit
        lmfitxps
        openpyxl
        pymatgen
      ]);
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = [ pythonEnv ];
        shellHook = ''export PYTHONPATH="./data_processing''${PYTHONPATH:+:$PYTHONPATH}"'';
      };
    };
}
