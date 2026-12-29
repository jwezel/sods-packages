# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_radian import nix_radian

# Nixpkgs builds radianWrapper with a source-less runCommand that wraps the
# radian binary and adds the recommended R libraries to R_LIBS_SITE.  Recreate
# the launcher around the SODS radian package in a compact package instead of
# importing the 423-package dependency graph.
_INSTALL = Shell(
  Text(
    r'''set -eu
radian_path=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^radian=//p' | head -n 1)
[ -n "$radian_path" ] || {
  echo 'radian-0.8.0-wrapper: radian input is missing' >&2
  exit 1
}
mkdir -p "$out/bin"
{
  printf '%s\n' '#!/bin/sh'
  printf 'exec "%s/bin/radian" "$@"\n' "$radian_path"
} > "$out/bin/radian"
chmod 755 "$out/bin/radian"'''
  )
)

nix_radian_0_8_0_wrapper = package(
  name='radian-0.8.0-wrapper',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_radian,),
  impure_host_toolchain=True,
  synopsis='21 century R console',
  home_page='https://github.com/randy3k/radian',
  license='MIT',
  needs_source_dir=False,
)
