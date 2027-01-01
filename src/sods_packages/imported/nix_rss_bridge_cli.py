# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_php import nix_php
from sods_packages.imported.nix_rss_bridge import nix_rss_bridge

# Nixpkgs builds this package with writeShellScriptBin: it is a generated CLI
# wrapper around php and the rss-bridge PHP application, so there is no upstream
# source to fetch.
_INSTALL = Text(r'''set -eu
input_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
$SODS_INPUTS
EOF
  return 1
}
php=$(input_path php)
rss_bridge=$(input_path rss-bridge)
for required in "$php" "$rss_bridge"; do
  if [ -z "$required" ]; then
    echo 'rss-bridge-cli: missing input' >&2
    exit 1
  fi
done
mkdir -p "$out/bin"
cat > "$out/bin/rss-bridge-cli" <<WRAPPER
#!/bin/sh
exec "$php/bin/php" "$rss_bridge/index.php" "\$@"
WRAPPER
chmod 755 "$out/bin/rss-bridge-cli"
''')

nix_rss_bridge_cli = package(
  name='rss-bridge-cli',
  version='2026-09-30',
  build_system=trivial_build_system,
  needs_source_dir=False,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    nix_php,
    nix_rss_bridge,
  ),
  impure_host_toolchain=True,
  synopsis='Command-line interface for RSS-Bridge',
  home_page='https://github.com/RSS-Bridge/rss-bridge',
  license='Unlicense',
)
