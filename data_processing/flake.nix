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
            };
            pymatgen-core = final.buildPythonPackage rec {
              pname = "pymatgen-core";
              version = "2026.12.15";
              pyproject = true;
              src = pkgs.fetchFromGitHub {
                owner = "materialsproject";
                repo = "pymatgen-core";
                tag = "v${version}";
                hash = "sha256-x+X/pL3LF4AODKnXF8PjEjfGGXSCtUx1O32/gFO+5mY=";
              };
              build-system = [
                final.cython
                final.numpy
                final.setuptools
                final.setuptools-scm
              ];
              dependencies = [
                final.bibtexparser_2
                final.joblib
                final.lxml
                final.matplotlib
                final.monty
                final.networkx
                final.numpy
                final.orjson
                final.palettable
                final.pandas
                final.plotly
                final.requests
                final.ruamel-yaml
                final.scipy
                final.spglib
                final.sympy
                final.tabulate
                final.tqdm
                final.uncertainties
              ];
              postInstall = ''
                rm -f $out/bin/pmg
              '';
            };
            pymatgen = final.buildPythonPackage rec {
              pname = "pymatgen";
              version = "2026.10.24";
              pyproject = true;
              src = pkgs.fetchFromGitHub {
                owner = "materialsproject";
                repo = "pymatgen";
                tag = "v${version}";
                hash = "sha256-AKkFbrquklzbGJDDblyTSDLiuBq1T76/+C5vYkWaybg=";
              };
              build-system = [
                final.cython
                final.numpy
                final.setuptools
                final.setuptools-scm
              ];
              dependencies = [
                final.pymatgen-core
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
