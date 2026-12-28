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
    r'''cp "$src" ./nrfconnect-bluetooth-low-energy.AppImage
chmod 755 ./nrfconnect-bluetooth-low-energy.AppImage
./nrfconnect-bluetooth-low-energy.AppImage --appimage-extract >/dev/null
mkdir -p "$out/opt" "$out/bin"
cp -a squashfs-root "$out/opt/nrfconnect-bluetooth-low-energy"
chmod -R u+w "$out/opt/nrfconnect-bluetooth-low-energy"
printf '#!/bin/sh\nexec "%s/opt/nrfconnect-bluetooth-low-energy/AppRun" "$@"\n' \
  "$out" > "$out/bin/nrfconnect-bluetooth-low-energy"
chmod 755 "$out/bin/nrfconnect-bluetooth-low-energy"
desktop="$out/opt/nrfconnect-bluetooth-low-energy/nrfconnect-bluetooth-low-energy.desktop"
if [ -f "$desktop" ]; then
  install -Dm444 "$desktop" \
    "$out/share/applications/nrfconnect-bluetooth-low-energy.desktop"
  sed -i 's|^Exec=.*|Exec=nrfconnect-bluetooth-low-energy %U|' \
    "$out/share/applications/nrfconnect-bluetooth-low-energy.desktop"
fi
icon="$out/opt/nrfconnect-bluetooth-low-energy/usr/share/icons/hicolor/512x512/apps/nrfconnect-bluetooth-low-energy.png"
if [ -f "$icon" ]; then
  install -Dm444 "$icon" \
    "$out/share/icons/hicolor/512x512/apps/nrfconnect-bluetooth-low-energy.png"
fi'''
  )
)

nix_nrfconnect_bluetooth_low_energy = package(
  name='nrfconnect-bluetooth-low-energy',
  version='4.0.4',
  source=origin(
    name='nrfconnect-bluetooth-low-energy-4.0.4.AppImage',
    sha256='02a40ypyn4w5yf21wpxxmkng1bql9dpfs14qa0gxi30qyz5j9gwq',
    url=(
      'https://github.com/NordicPlayground/pc-nrfconnect-ble-standalone/'
      'releases/download/v4.0.4/'
      'nrfconnect-bluetooth-low-energy-4.0.4-x86_64.AppImage'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Nordic Semiconductor Bluetooth low energy app for nRF Connect for Desktop',
  home_page='https://docs.nordicsemi.com/bundle/nrf-connect-ble/page/index.html',
  license='Unfree',
)
