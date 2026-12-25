# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' dxvk is a source-less wrapper that cross-compiles dxvk_3 for
# Windows with mingw and wraps the DLLs with setup_dxvk.sh.  SODS cannot
# cross-compile here, so use the upstream release archive's prebuilt Windows
# DLLs and the same setup script from the pinned Nixpkgs revision.
_INSTALL = Shell(
  Text(
    r'''set -eu
setup=$(printf '%s\n' "${SODS_SOURCES:-}" |
  sed -n 's/^setup_dxvk\.sh=//p' | head -n 1)
if [ -z "$setup" ]; then
  echo 'dxvk: setup_dxvk.sh source is missing' >&2
  exit 1
fi
mkdir -p "$out/bin" "$bin/x64" "$bin/x32"
install -m 0644 x64/*.dll "$bin/x64/"
install -m 0644 x32/*.dll "$bin/x32/"
ln -s "$bin/x64" "$lib/x64"
ln -s "$bin/x32" "$lib/x32"
sed \
  -e '1s|^#!.*|#!/usr/bin/env bash|' \
  -e "s|@dxvk32@/bin|$bin/x32|g" \
  -e "s|@dxvk64@/bin|$bin/x64|g" \
  -e "s|@version@|$SODS_VERSION|g" \
  "$setup" > "$out/bin/setup_dxvk.sh"
chmod 0755 "$out/bin/setup_dxvk.sh"'''
  )
)

nix_dxvk = package(
  name='dxvk',
  version='3.1.1',
  source=origin(
    name='dxvk-3.1.1.tar.gz',
    sha256='sha256-QFZbSnJKrcRDP6TgELSyORbZsfG67uZOFxhtuU9U5gg=',
    url='https://github.com/doitsujin/dxvk/releases/download/v3.1.1/dxvk-3.1.1.tar.gz',
  ),
  sources=(
    origin(
      name='setup_dxvk.sh',
      sha256='sha256-twZVKwkONYw7ddUZ38XiZz4FR5AelStrY0GJMwk+Nc0=',
      url='https://raw.githubusercontent.com/NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/pkgs/by-name/dx/dxvk/setup_dxvk.sh',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  outputs=('out', 'bin', 'lib'),
  impure_host_toolchain=True,
  synopsis='Setup script for DXVK',
  home_page='https://github.com/doitsujin/dxvk',
  license='Zlib',
)
