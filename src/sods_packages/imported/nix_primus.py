# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_primus_lib import nix_primus_lib

# Nixpkgs primus is a source-less writeScriptBin wrapper around primus-lib.
# The package installs the primusrun shell script that exposes primus-lib's
# libGL to the wrapped command through LD_LIBRARY_PATH.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
primus_lib=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^primus-lib=//p' | head -n 1)
if [ -z "$primus_lib" ]; then
  echo 'primus: primus-lib input not found' >&2
  exit 1
fi
{
  printf '%s\n' '#!/bin/sh'
  printf 'export LD_LIBRARY_PATH=%s/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}\n' "$primus_lib"
  printf '%s\n' 'export __GLVND_DISALLOW_PATCHING=1'
  printf '%s\n' 'exec "$@"'
} > "$out/bin/primusrun"
chmod 755 "$out/bin/primusrun"'''
  )
)

nix_primus = package(
  name='primus',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_primus_lib,),
  impure_host_toolchain=True,
  synopsis='Low-overhead client-side GPU offloading (primusrun wrapper)',
  home_page='https://github.com/amonakov/primus',
  license='BSD-2-Clause',
)
