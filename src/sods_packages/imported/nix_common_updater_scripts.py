# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds common-updater-scripts with dontUnpack = true and copies the
# scripts directory shipped inside the Nixpkgs checkout.  Fetch the five
# scripts directly from the pinned Nixpkgs revision, since they have no
# separate upstream release archive.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/common-updater/scripts/'
)
_SCRIPTS = (
  (
    'list-archive-two-levels-versions',
    'sha256-vgiGLXYT10RayA1wK9ZGQYcVJ86AvIGpVKaORCs6EgE=',
  ),
  (
    'list-directory-versions',
    'sha256-H9Rs9zwF5x2j+wVuxTeLFxuR//Bw4e1ekBPdJhAx6b0=',
  ),
  (
    'list-git-tags',
    'sha256-UaekFo5T2gi0ExjEbENWyZHwQUiASSs2NZnex69F8Uw=',
  ),
  (
    'mark-broken',
    'sha256-PCTPdCuB7csBbu+pir4EvZuNoyfq5C255MYYecinxTo=',
  ),
  (
    'update-source-version',
    'sha256-+/EduwykwFcDynOaJBIx39WY03ASLUGnBKOEbLRaOMI=',
  ),
)

_INSTALL = Text(
  r'''set -eu
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  case "$name" in
    list-archive-two-levels-versions|list-directory-versions|list-git-tags|mark-broken|update-source-version)
      install -Dm755 "$path" "$out/bin/$name"
      ;;
    *)
      echo "common-updater-scripts: unexpected source $name" >&2
      exit 1
      ;;
  esac
done <<EOF
$SODS_SOURCES
EOF
# The Nixpkgs recipe wraps the Python script with python3, whose interpreter
# is invoked as python3 rather than python.
sed -i '1s|^#!/usr/bin/env python$|#!/usr/bin/env python3|' \
  "$out/bin/list-directory-versions"'''
)

nix_common_updater_scripts = package(
  name='common-updater-scripts',
  version='0',
  sources=tuple(
    origin(
      name=name,
      sha256=sha256,
      url=f'{_NIXPKGS_RAW}{name}',
      executable=True,
    )
    for name, sha256 in _SCRIPTS
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Scripts for updating package sources and metadata in Nixpkgs',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
