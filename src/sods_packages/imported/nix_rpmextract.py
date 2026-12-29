# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds rpmextract from a script local to the Nixpkgs checkout
# (``pkgs/by-name/rp/rpmextract/rpmextract.sh``) substituted with the rpm and
# cpio store paths, so the derivation exposes no fetchable upstream source.
# Fetch that script from the pinned Nixpkgs revision and recreate the
# substitutions, resolving the shell from the SODS bash package.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/by-name/rp/rpmextract/rpmextract.sh'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
bash=
while IFS='=' read -r name path; do
  if [ "$name" = 'bash' ]; then
    bash=$path
  fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$bash" ]; then
  echo 'rpmextract: missing bash input' >&2
  exit 1
fi
mkdir -p "$out/bin"
sed \
  -e "1s|.*|#!$bash/bin/sh -e|" \
  -e 's|@rpm@/bin/rpm2cpio|rpm2cpio|g' \
  -e 's|@cpio@/bin/cpio|cpio|g' \
  "$src" > "$out/bin/rpmextract"
chmod 755 "$out/bin/rpmextract"'''
  )
)

nix_rpmextract = package(
  name='rpmextract',
  version='6.1.0',
  source=origin(
    name='rpmextract.sh',
    sha256='90899584e794a81a33688e3eae177ccc7d0248d63e9c3c3fa1f408cb4e636c60',
    url=_NIXPKGS_RAW,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash,),
  impure_host_toolchain=True,
  synopsis='Script to extract RPM archives',
  home_page='https://github.com/rpm-software-management/rpm',
  license='GPL-2.0-only',
)
