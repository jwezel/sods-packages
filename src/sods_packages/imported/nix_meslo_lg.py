# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs fetches two archives and unzips both in its custom unpackPhase; the
# fonts are then installed directly into share/fonts/truetype.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/fonts/truetype"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sources="${SODS_SOURCES:-}"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  unzip -q -o "$path" -d "$work"
done <<EOF
$sources
EOF
find "$work" -iname '*.ttf' -print0 | xargs -0 -r install -m644 -D -t "$out/share/fonts/truetype"'''
  )
)

nix_meslo_lg = package(
  name='meslo-lg',
  version='1.2.1',
  sources=(
    origin(
      name='Meslo-LG-v1.2.1.zip',
      sha256='1l08mxlzaz3i5bamnfr49s2k4k23vdm64b8nz2ha33ysimkbgg6h',
      url=(
        'https://raw.githubusercontent.com/andreberg/Meslo-Font/'
        '09a431d546d211130352c28eb0466e5d7d5aeaf0/dist/v1.2.1/'
        'Meslo%20LG%20v1.2.1.zip'
      ),
    ),
    origin(
      name='Meslo-LG-DZ-v1.2.1.zip',
      sha256='0lnbkrvcpgz9chnvix79j6fiz36wj6n46brb7b1746182rl1l875',
      url=(
        'https://raw.githubusercontent.com/andreberg/Meslo-Font/'
        '09a431d546d211130352c28eb0466e5d7d5aeaf0/dist/v1.2.1/'
        'Meslo%20LG%20DZ%20v1.2.1.zip'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_unzip,),
  impure_host_toolchain=True,
  synopsis='Customized version of Apple’s Menlo-Regular font',
  home_page='https://github.com/andreberg/Meslo-Font/',
  license='Apache-2.0',
)
