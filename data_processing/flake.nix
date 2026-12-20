{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };
  outputs = {
    self,
    nixpkgs,
  }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      pythonEnv = (
        pkgs.python3.override {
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
              ];
            };
            pymatgen = final.buildPythonPackage rec {
              pname = "pymatgen";
              version = "2025.10.7";
              pyproject = true;
              src = pkgs.fetchFromGitHub {
                owner = "materialsproject";
                repo = "pymatgen";
                tag = "v${version}";
                hash = "sha256-pbnWSmU2rtqUbjZBmzJz3HE1t5zZTJv7HSfrcVUFxmU=";
              };
              build-system = [
                final.cython
                final.setuptools
              ];
              dependencies = [
                final.bibtexparser
                final.joblib
                final.matplotlib
                final.monty
                final.networkx
                final.numpy
                final.orjson
                final.palettable
                final.pandas
                final.plotly
                final.pybtex
                final.requests
                final.ruamel-yaml
                final.scipy
                final.spglib
                final.sympy
                final.tabulate
                final.tqdm
                final.uncertainties
              ];
              pythonImportsCheck = [
                "pymatgen"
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
