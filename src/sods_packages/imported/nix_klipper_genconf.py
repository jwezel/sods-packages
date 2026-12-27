# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_gnumake import nix_gnumake
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Nixpkgs defines klipper-genconf with writeShellApplication around inline
# script text that runs klipper's menuconfig against the read-only klipper
# source tree.  The recipe has no fetchable source of its own, so recreate the
# wrapper script manually and ship the klipper source tree it points at.  The
# klipper source is the same GitHub revision Nixpkgs pins for klipper, and
# python3/gnumake are the wrapper's runtime inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
python3=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^python3-minimal=//p' | head -n 1)
gnumake=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnumake=//p' | head -n 1)
for value in "$python3" "$gnumake"; do
  if [ -z "$value" ]; then
    echo 'klipper-genconf: missing python3-minimal or gnumake input' >&2
    exit 1
  fi
done

mkdir -p "$out/bin" "$out/share/klipper"
cp -a "$src/." "$out/share/klipper/"
{
  printf '%s\n' '#!/bin/sh'
  printf '%s\n' 'set -eu'
  printf 'export PATH=%s/bin:%s/bin${PATH:+:$PATH}\n' "$python3" "$gnumake"
  printf 'klipper_src=%s\n' "$out/share/klipper"
  cat <<'SCRIPT'
CURRENT_DIR=$(pwd)
TMP=$(mktemp -d)
make -C "$klipper_src" OUT="$TMP" KCONFIG_CONFIG="$CURRENT_DIR/config" menuconfig
rm -rf "$TMP" config.old
printf '\nYour firmware configuration for klipper:\n\n'
cat config
SCRIPT
} > "$out/bin/klipper-genconf"
chmod 755 "$out/bin/klipper-genconf"'''
  )
)

nix_klipper_genconf = package(
  name='klipper-genconf',
  version='0',
  source=origin(
    name='source',
    sha256='0f8w9g9r378cwr7kc8kpgbb6wwaaq19vrrsmfkibis178f2jvgp3',
    url='https://github.com/Klipper3d/klipper/archive/f7e0207c4e82c1961476874aad070b1dfc76667e.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_python3_minimal,
    nix_gnumake,
  ),
  impure_host_toolchain=True,
  synopsis='Firmware configuration generator for Klipper',
  home_page='https://github.com/Klipper3d/klipper',
  license='GPL-3.0-only',
)
