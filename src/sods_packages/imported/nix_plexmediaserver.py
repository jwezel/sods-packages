# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_dpkg import nix_dpkg

# Nixpkgs unpacks the prebuilt Plex .deb with dpkg's setup hook and installs
# usr/lib/plexmediaserver, moving the bundled plugin database to the
# 'basedb' output.  SODS has no dpkg setup hook, so unpack the archive with
# dpkg-deb directly and install the payload the same way.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/plexmediaserver-unpacked"
mkdir -p "$unpacked" "$out/lib" "$basedb"
dpkg-deb -x "$src" "$unpacked"
cp -dr --no-preserve='ownership' \
  "$unpacked/usr/lib/plexmediaserver" "$out/lib/"
database="$out/lib/plexmediaserver/Resources/com.plexapp.plugins.library.db"
cp "$database" "$basedb/com.plexapp.plugins.library.db"
ln -fs /db "$database"'''
  )
)

nix_plexmediaserver = package(
  name='plexmediaserver',
  version='1.43.6.11212-fa660d0cd',
  source=origin(
    name='plexmediaserver_1.43.6.11212-fa660d0cd_amd64.deb',
    sha256='0rfvw4gk6k78s5q6l0r8vyyd2mhccwk0y4a6gfml3lzrsdjwdz5z',
    url='https://downloads.plex.tv/plex-media-server-new/1.43.6.11212-fa660d0cd/debian/plexmediaserver_1.43.6.11212-fa660d0cd_amd64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  outputs=('out', 'basedb'),
  inputs=(
    nix_dpkg,
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Media library streaming server',
  home_page='https://plex.tv/',
  license='LicenseRef-nixos-unfree',
)
