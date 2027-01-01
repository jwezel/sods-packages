# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# Reuse the compact yquake2 engine built for yquake2-ctf so this wrapper does
# not pull the full SDL3/curl dependency graph.
from sods_packages.imported.nix_yquake2_ctf import _yquake2 as _yquake2_engine

# Nixpkgs' yquake2-ground-zero is a source-less buildEnv wrapper that merges
# the yquake2 engine with the Ground Zero (rogue) game module.  Build the mod
# from its upstream release and generate the wrapper launchers.

_BUILD = Shell(
  Text(
    'make -j"${SODS_JOBS:-1}" '
    'CFLAGS="-O2 -Wall -pipe -fomit-frame-pointer -std=gnu17"'
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
yquake2_path=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^yquake2=//p' | head -n 1)
if [ -z "$yquake2_path" ]; then
  echo 'yquake2-ground-zero: yquake2 input is missing' >&2
  exit 1
fi
mkdir -p "$out/lib/yquake2/rogue" "$out/bin"
cp -a release/* "$out/lib/yquake2/rogue/"
for prog in yquake2 yq2ded; do
  case "$prog" in
    yquake2) launcher="yquake2-ground-zero" ;;
    yq2ded) launcher="yq2ded-ground-zero" ;;
  esac
  printf '#!/bin/sh\nexec "%s/bin/%s" +set game rogue "$@"\n' "$yquake2_path" "$prog" \
    > "$out/bin/$launcher"
  chmod 755 "$out/bin/$launcher"
done'''
  )
)

nix_yquake2_ground_zero = package(
  name='yquake2-ground-zero',
  version='8.70',
  source=origin(
    name='rogue-ROGUE_2_16',
    sha256='1w7qfhz208f7qqplwa1xhisvl1i90hpxnfl3d9zcikl4z9rsfslf',
    url='https://github.com/yquake2/rogue/archive/ROGUE_2_16.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('bootstrap')
  .skip('configure')
  .skip('check')
  .replace('build', (_BUILD,))
  .replace('install', (_INSTALL,)),
  inputs=(_yquake2_engine,),
  impure_host_toolchain=True,
  synopsis="'Ground Zero' for Yamagi Quake II",
  home_page='https://www.yamagi.org/quake2/',
  license='unfree',
)
