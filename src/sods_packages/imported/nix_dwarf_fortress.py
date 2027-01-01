# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The upstream archive has no top-level directory, so unpack it in place
# instead of using the generic --strip-components unpack script.
_UNPACK = Shell(Text('tar xf "$src"'))

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
cp -a . "$out/"
find "$out" -type d -exec chmod 0755 {} \;
find "$out" -type f -exec chmod 0644 {} \;
chmod +x "$out/dwarfort"
if [ -f "$out/df" ]; then chmod +x "$out/df"; fi
if [ -f "$out/run_df" ]; then chmod +x "$out/run_df"; fi
if [ -d "$out/libs" ]; then
  rm -f "$out/libs/"*.so "$out/libs/"*.so.* "$out/libs/"*.dylib
fi'''
  )
)

nix_dwarf_fortress = package(
  name='dwarf-fortress',
  version='53.17',
  source=origin(
    name='df_53_17_linux.tar.bz2',
    sha256='sha256-htvyAwgF+JHos+m00N5AWrwcR3s0PSlZ7l8gW3m2nKM=',
    url='https://www.bay12games.com/dwarves/df_53_17_linux.tar.bz2',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Single-player fantasy game with a randomly generated adventure world',
  home_page='https://www.bay12games.com/dwarves/',
  license='LicenseRef-nixos-unfreeRedistributable',
)
