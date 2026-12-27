# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_binutils import nix_binutils

# Nixpkgs defines libopcodes as a source-less shim whose only purpose is to
# expose binutils' ``lib`` and ``dev`` outputs (the BFD/opcodes libraries and
# their headers).  Re-export those files from the SODS binutils package.
_INSTALL = Shell(
  Text(
    r'''set -eu
binutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^binutils=//p' | head -n 1)
if [ -z "$binutils" ]; then
  echo 'libopcodes: binutils input is missing' >&2
  exit 1
fi
if [ ! -d "$binutils/lib" ] && [ ! -d "$binutils/include" ]; then
  echo 'libopcodes: binutils input has no lib or include directory' >&2
  exit 1
fi
mkdir -p "$out"
for directory in include lib; do
  if [ -d "$binutils/$directory" ]; then
    mkdir -p "$out/$directory"
    cp -a "$binutils/$directory/." "$out/$directory/"
  fi
done'''
  )
)

nix_libopcodes = package(
  name='libopcodes',
  version='2.46',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_binutils,),
  impure_host_toolchain=True,
  synopsis='Library from binutils for manipulating machine code',
  home_page='https://www.gnu.org/software/binutils/',
  license='GPL-3.0-or-later',
  needs_source_dir=False,
)
