# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bison
from sods.pkgs.buildsystems import (
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds boost-build with bootstrap.sh and b2 instead of the generic
# GNU phases (there is no configure script or Makefile).
_BUILD = Shell(
  Text(
    r'''set -eu
if [ -f src/engine/build.sh ]; then
  sed -i '1s|^#!.*|#!/bin/bash|' src/engine/build.sh
fi
./bootstrap.sh'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
./b2 install --prefix="$out"
test -e "$out/bin/bjam" || ln -s b2 "$out/bin/bjam"'''
  )
)

nix_boost_build = package(
  name='boost-build',
  version='4.4.1',
  source=origin(
    name='source',
    sha256='1r4rwlq87ydmsdqrik4ly5iai796qalvw7603mridg2nwcbbnf54',
    url='https://github.com/boostorg/build/archive/refs/tags/4.4.1.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), _BUILD)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    bison,
  ),
  impure_host_toolchain=True,
  synopsis='',
  home_page='https://www.boost.org/build/',
  license='BSL-1.0',
)
