# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs marks the Apotheosis X archive as unfree and fetches it through
# requireFile, which hides the download URL inside a failing builder script.
# The Gentoo dev-files mirror hosts the same archive with the matching hash.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/data/alephone" "$out/share/applications"
cp -a . "$out/data/alephone/"
cat > "$out/bin/alephone" <<EOF
#!/bin/sh
exec alephone "$out/data/alephone" "\$@"
EOF
chmod 755 "$out/bin/alephone"
cat > "$out/share/applications/apotheosis-x.desktop" <<EOF
[Desktop Entry]
Name=Marathon Apotheosis X
Comment=Total conversion for Marathon Infinity running on the Aleph One engine
Exec=$out/bin/alephone
Type=Application
Categories=Game;
EOF'''
  )
)

nix_apotheosis_x = package(
  name='apotheosis-x',
  version='1.1',
  source=origin(
    name='Apotheosis_X_1.1.zip',
    sha256='sha256-4Y/RQQeN4VTpig8ZyxUpVHwzN8W8ciTBCkSzND8SMbs=',
    url=(
      'https://deps.gentoo.zip/games-fps/alephone-apotheosis-x/'
      'Apotheosis_X_1.1.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(nix_unzip,),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Total conversion for Marathon Infinity running on the Aleph One engine',
  home_page='https://simplici7y.com/items/apotheosis-x-5',
  license='LicenseRef-nixos-unfree',
)
