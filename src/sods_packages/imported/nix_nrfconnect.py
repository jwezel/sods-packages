# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt Linux AppImage with appimageTools.wrapType2 and
# adds the unfree segger-jlink-headless package to its environment.  The
# AppImage itself is self-contained, so extract it and install the desktop
# launcher directly.  The SEGGER J-Link pack cannot be fetched with a plain
# HTTP GET (its download form requires a POSTed licence acceptance field).
_INSTALL = Shell(
  Text(
    r'''cp "$src" ./nrfconnect.AppImage
chmod 755 ./nrfconnect.AppImage
./nrfconnect.AppImage --appimage-extract >/dev/null
mkdir -p "$out/opt" "$out/bin"
cp -a squashfs-root "$out/opt/nrfconnect"
chmod -R u+w "$out/opt/nrfconnect"
printf '#!/bin/sh\nexec "%s/opt/nrfconnect/AppRun" "$@"\n' "$out" > "$out/bin/nrfconnect"
chmod 755 "$out/bin/nrfconnect"
if [ -f "$out/opt/nrfconnect/nrfconnect.desktop" ]; then
  install -Dm444 "$out/opt/nrfconnect/nrfconnect.desktop" \
    "$out/share/applications/nrfconnect.desktop"
  sed -i 's|^Exec=.*|Exec=nrfconnect %U|' "$out/share/applications/nrfconnect.desktop"
fi
icon="$out/opt/nrfconnect/usr/share/icons/hicolor/512x512/apps/nrfconnect.png"
if [ -f "$icon" ]; then
  install -Dm444 "$icon" "$out/share/icons/hicolor/512x512/apps/nrfconnect.png"
fi'''
  )
)

nix_nrfconnect = package(
  name='nrfconnect',
  version='5.3.1',
  source=origin(
    name='nrfconnect-5.3.1.AppImage',
    sha256='1xwvfv0fzxflgy4yds3z3zidb946dkqi2mghb8ih92k37zq5h6i1',
    url=(
      'https://eu.files.nordicsemi.com/ui/api/v1/download?'
      'repoKey=web-assets-com_nordicsemi&path=external%2fswtools%2fncd%2f'
      'launcher%2fv5.3.1%2fnrfconnect-5.3.1-x86_64.AppImage'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Nordic Semiconductor nRF Connect for Desktop',
  home_page=(
    'https://www.nordicsemi.com/Products/Development-tools/'
    'nRF-Connect-for-desktop'
  ),
  license='Unfree',
)
