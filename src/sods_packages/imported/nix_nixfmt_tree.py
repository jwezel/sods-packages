# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_nixfmt import nix_nixfmt
from sods_packages.imported.nix_treefmt import nix_treefmt

# Nixpkgs builds nixfmt-tree with treefmt.withConfig: it copies the treefmt
# package, writes a treefmt.toml configuring nixfmt for .nix files, and wraps
# treefmt to pass --config-file and put nixfmt on PATH.  Recreate that wrapper
# around the SODS treefmt and nixfmt packages instead of importing the
# source-less wrapper derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
treefmt=$(input_path treefmt)
nixfmt=$(input_path nixfmt)
[ -n "$treefmt" ] || {
  echo 'nixfmt-tree: treefmt input is missing' >&2
  exit 1
}
[ -n "$nixfmt" ] || {
  echo 'nixfmt-tree: nixfmt input is missing' >&2
  exit 1
}
mkdir -p "$out"
cp -a "$treefmt"/. "$out/"
chmod -R u+w "$out"
mv "$out/bin/treefmt" "$out/bin/treefmt-wrapped"
mkdir -p "$out/share/nixfmt-tree"
cat > "$out/share/nixfmt-tree/treefmt.toml" <<'EOF'
on-unmatched = "info"

[formatter.nixfmt]
command = "nixfmt"
includes = ["*.nix"]
EOF
cat > "$out/bin/treefmt" <<EOF
#!/bin/sh
PATH="$nixfmt/bin\${PATH:+:\$PATH}"
export PATH
exec "$out/bin/treefmt-wrapped" --config-file "$out/share/nixfmt-tree/treefmt.toml" "\$@"
EOF
chmod 755 "$out/bin/treefmt"'''
  )
)

nix_nixfmt_tree = package(
  name='nixfmt-tree',
  version='2.6.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_treefmt,
    nix_nixfmt,
  ),
  impure_host_toolchain=True,
  synopsis='Official Nix formatter zero-setup starter using treefmt',
  home_page='https://github.com/NixOS/nixfmt',
  license='MIT',
  needs_source_dir=False,
)
