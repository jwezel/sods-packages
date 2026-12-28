# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_perl import nix_perl

# Nixpkgs installs the dll-fixer.pl helper that lives in the Nixpkgs checkout
# with ``dontUnpack``; it has no separate upstream release archive.  Fetch the
# script from the pinned Nixpkgs revision and point its interpreter at the SODS
# perl package, matching the recipe's ``substitute`` call.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/by-name/mo/monoDLLFixer/dll-fixer.pl'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
perl=
while IFS='=' read -r name path; do
  if [ "$name" = 'perl' ]; then
    perl=$path
  fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$perl" ]; then
  echo 'mono-dll-fixer: missing perl input' >&2
  exit 1
fi
mkdir -p "$out/bin"
sed "1s|.*|#!$perl/bin/perl -w|" "$src" > "$out/bin/mono-dll-fixer"
chmod 755 "$out/bin/mono-dll-fixer"'''
  )
)

nix_mono_dll_fixer = package(
  name='mono-dll-fixer',
  version='27.05',
  source=origin(
    name='dll-fixer.pl',
    sha256='sha256-T9aoF3s9MgP+0Y/MPBddRE4ugFDDGd/+zdVmVhtF0+4=',
    url=_NIXPKGS_RAW,
    executable=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(nix_perl,),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='',
)
