# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_perl import nix_perl

# Nixpkgs wraps the generate-cacerts.pl helper that lives in the Nixpkgs
# checkout with ``writers.writePerl``; it has no separate upstream release
# archive.  Fetch the script from the pinned Nixpkgs revision and point its
# interpreter at the SODS perl package, matching the writer's shebang.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/by-name/jr/jre-generate-cacerts/generate-cacerts.pl'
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
  echo 'jre-generate-cacerts: missing perl input' >&2
  exit 1
fi
mkdir -p "$out/bin"
sed "1s|.*|#!$perl/bin/perl|" "$src" > "$out/bin/jre-generate-cacerts"
chmod 755 "$out/bin/jre-generate-cacerts"'''
  )
)

nix_jre_generate_cacerts = package(
  name='jre-generate-cacerts',
  version='0',
  source=origin(
    name='generate-cacerts.pl',
    sha256='sha256-gLe9ZHf9q6z7ww7PZZtKbpV1qIsmMfL97F0B6BlwLLk=',
    url=_NIXPKGS_RAW,
    executable=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(nix_perl,),
  impure_host_toolchain=True,
  synopsis="Generate a JKS cacerts keystore from OpenSSL's certificate bundle",
  home_page='https://github.com/NixOS/nixpkgs',
  license='GPL-2.0-or-later',
)
