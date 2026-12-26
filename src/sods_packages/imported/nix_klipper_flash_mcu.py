# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines klipper-flash with writeShellApplication around inline script
# text, so the recipe has no fetchable source.  The default variant (mcu
# "mcu", simulator.cfg) is a message stub that tells the user the simulator
# board is not supported and where to find the firmware built by the separate
# klipper-firmware-mcu package.  Recreate that script instead of importing the
# source-less derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
{
  printf '%s\n' '#!/bin/sh'
  printf '%s\n' 'set -o errexit'
  printf '%s\n' 'set -o nounset'
  printf '%s\n' 'set -o pipefail'
  printf '%s\n' ''
  printf '%s\n' 'cat <<EOF'
  printf '%s\n' 'Board pair /simulator (config simulator.cfg) is not supported in NixOS auto flashing script.'
  printf '%s\n' 'Please manually flash the firmware using the appropriate tool for your board.'
  printf '%s\n' 'Built firmware is provided by the klipper-firmware-mcu package.'
  printf '%s\n' 'EOF'
} > "$out/bin/klipper-flash-mcu"
chmod 755 "$out/bin/klipper-flash-mcu"'''
  )
)

nix_klipper_flash_mcu = package(
  name='klipper-flash-mcu',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Flash script for Klipper firmware',
  home_page='https://www.klipper3d.org/',
  license='GPL-3.0-only',
)
