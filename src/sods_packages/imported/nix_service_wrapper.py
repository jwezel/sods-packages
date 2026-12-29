# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' service-wrapper is a source-less runCommand that installs a
# modified Ubuntu init-system-helpers ``service`` script stored in the Nixpkgs
# tree.  Fetch that script from the pinned revision and substitute the shell
# and coreutils placeholders the way replaceVarsWith does.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
[ -n "$bash" ] || {
  echo 'service-wrapper: bash input is missing' >&2
  exit 1
}
[ -n "$coreutils" ] || {
  echo 'service-wrapper: coreutils input is missing' >&2
  exit 1
}
mkdir -p "$out/bin"
sed \
  -e "1s|^#!.*|#!$bash/bin/bash|" \
  -e "s|@coreutils@|$coreutils|g" \
  "$src" > "$out/bin/service"
chmod 755 "$out/bin/service"
ln -s "$out/bin" "$out/sbin"'''
  )
)

nix_service_wrapper = package(
  name='service-wrapper',
  version='19.04',
  source=origin(
    name='service-wrapper.sh',
    sha256='0mk3szyznla05gfywar73cmg70qw37wrrvv0zp82iyvmp45kky1z',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/se/service-wrapper/service-wrapper.sh'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(bash, coreutils),
  impure_host_toolchain=True,
  synopsis='Convenient wrapper for the systemctl commands, borrow from Ubuntu',
  home_page='',
  license='GPL-2.0-or-later',
)
