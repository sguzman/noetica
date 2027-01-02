{
  description = "Noetica living intellectual portfolio";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/25.11";
  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      each = nixpkgs.lib.genAttrs systems;
      pkgsFor = system: import nixpkgs { inherit system; };
      pythonFor = pkgs: pkgs.python3.withPackages (ps: [ ps.markdown-it-py ]);
    in {
      devShells = each (system: let pkgs = pkgsFor system; in {
        default = pkgs.mkShell { packages = [ (pythonFor pkgs) ]; };
      });
      packages = each (system: let pkgs = pkgsFor system; in {
        default = pkgs.runCommand "noetica-site" {
          nativeBuildInputs = [ (pythonFor pkgs) ];
          src = self;
        } ''
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_revisions.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_relationship_audit.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_concept_corollaries.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_catalog_coverage.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_bip143_example.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/test_eip1559_example.py"
          PYTHONDONTWRITEBYTECODE=1 python "$src/tooling/audit_relationships.py" --root "$src" --check
          python "$src/tooling/build.py" --root "$src" --out "$out"
          python "$src/tooling/check.py" --root "$src" --site "$out"
        '';
      });
      checks = each (system: { site = self.packages.${system}.default; });
    };
}
