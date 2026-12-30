# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_steam_unwrapped import nix_steam_unwrapped

# Nixpkgs defines steamWithMillennium as a buildFHSEnv wrapper around
# steam-unwrapped with Millennium's bootstrap library added to the runtime.
# SODS has no FHS environment builder, so recreate the launcher around the
# imported steam-unwrapped package.
_INSTALL = Shell(
  Text(
    r'''set -eu
steam=
while IFS='=' read -r name path; do
  case "$name" in
    steam-unwrapped) steam=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
[ -n "$steam" ] || {
  echo 'steam-with-millennium: steam-unwrapped input is missing' >&2
  exit 1
}
mkdir -p "$out/bin" "$out/share/applications"
{
  printf '%s\n' '#!/bin/sh'
  printf 'exec "%s/bin/steam" "$@"\n' "$steam"
} > "$out/bin/steam"
chmod 755 "$out/bin/steam"
ln -s "$steam/share" "$out/share/share"
ln -s "$steam/share/applications/steam.desktop" \
  "$out/share/applications/steam.desktop"'''
  )
)

nix_steam_with_millennium = package(
  name='steam-with-millennium',
  version='1.0.0.87',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_steam_unwrapped,),
  impure_host_toolchain=True,
  synopsis='Digital distribution platform (with Millennium theming support)',
  home_page='https://store.steampowered.com/',
  license='',
  needs_source_dir=False,
)
