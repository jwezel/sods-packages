# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt Fastmail desktop app in a derivation that only
# unpacks its AppImage with appimageTools.extract; the final derivation exposes
# no src attribute.  Install the official self-contained Linux AppImage directly.
_INSTALL = Text(
  r'''cp "$src" ./fastmail.AppImage
chmod 755 ./fastmail.AppImage
./fastmail.AppImage --appimage-extract >/dev/null
mkdir -p "$out/opt" "$out/bin"
cp -a squashfs-root "$out/opt/fastmail"
chmod -R u+w "$out/opt/fastmail"
printf '#!/bin/sh\nexec "%s/opt/fastmail/AppRun" "$@"\n' "$out" > "$out/bin/fastmail"
chmod 755 "$out/bin/fastmail"
if [ -f "$out/opt/fastmail/fastmail.desktop" ]; then
  install -D "$out/opt/fastmail/fastmail.desktop" \
    "$out/share/applications/fastmail.desktop"
elif [ -f "$out/opt/fastmail/usr/share/applications/fastmail.desktop" ]; then
  install -D "$out/opt/fastmail/usr/share/applications/fastmail.desktop" \
    "$out/share/applications/fastmail.desktop"
fi
if [ -f "$out/share/applications/fastmail.desktop" ]; then
  sed -i 's|^Exec=.*|Exec=fastmail %U|' "$out/share/applications/fastmail.desktop"
fi
for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256 512x512 1024x1024; do
  for icon in \
    "$out/opt/fastmail/usr/share/icons/hicolor/$size/apps/fastmail.png" \
    "$out/opt/fastmail/$size/apps/fastmail.png"; do
    if [ -f "$icon" ]; then
      install -D "$icon" "$out/share/icons/hicolor/$size/apps/fastmail.png"
      break
    fi
  done
done'''
)

nix_fastmail_desktop = package(
  name='fastmail-desktop',
  version='1.9.0',
  source=origin(
    name='com.fastmail.Fastmail-1.9.0.AppImage',
    sha256=(
      'sha512-v+y7AmElzR+399vA8821gz8a4uHJoKxW5n+/EZ/trMhzkOY8fAoKvoYbVE1'
      'SqKwOwR6toLYKsyUQIXFIeUb4TQ=='
    ),
    url=(
      'https://dl.fastmailcdn.com/desktop/production/linux/x64/'
      'com.fastmail.Fastmail-1.9.0.AppImage'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Dedicated desktop app for Fastmail',
  home_page='https://www.fastmail.com/blog/desktop-app/',
  license='LicenseRef-nixos-unfree',
)
