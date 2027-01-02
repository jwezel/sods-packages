# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_tuxclocker_nvidia_plugin import (
  nix_tuxclocker_nvidia_plugin,
)
from sods_packages.imported.nix_tuxclocker_plugins import nix_tuxclocker_plugins

# Nixpkgs defines tuxclocker-plugins-with-unfree as a symlinkJoin over the
# tuxclocker plugins and the optional nvidia plugin.  Both packages are
# source-ful imported recipes; merge their output trees the way symlinkJoin
# does.
_INSTALL = Shell(
  Text(
    r'''set -eu
plugins=
nvidia=
while IFS='=' read -r name path; do
  case "$name" in
    tuxclocker-plugins) plugins=$path ;;
    tuxclocker-nvidia-plugin) nvidia=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$plugins" ] || [ -z "$nvidia" ]; then
  echo 'tuxclocker-plugins-with-unfree: missing plugin inputs' >&2
  exit 1
fi
mkdir -p "$out"
cp -a "$plugins/." "$out/"
chmod -R u+w "$out"
cp -a "$nvidia/." "$out/"
# cp -a copies the input root's read-only store mode onto $out.
chmod u+w "$out"'''
  )
)

nix_tuxclocker_plugins_with_unfree = package(
  name='tuxclocker-plugins-with-unfree',
  version='1.5.1-unstable-2026-08-19',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_tuxclocker_nvidia_plugin, nix_tuxclocker_plugins),
  impure_host_toolchain=True,
  synopsis='Qt overclocking tool for GNU/Linux',
  home_page='https://github.com/Lurkki14/tuxclocker',
  license='GPL-3.0-only',
)
