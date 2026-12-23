# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds the Electron client from the Actual monorepo with Yarn Berry
# and a shared Electron runtime.  Upstream also publishes a self-contained
# Linux AppImage with the bundled application resources and libraries, which is
# what the desktop release installs.
_INSTALL = Shell(
  Text(
    r'''cp "$src" ./Actual.AppImage
chmod 755 ./Actual.AppImage
./Actual.AppImage --appimage-extract >/dev/null
mkdir -p "$out/opt" "$out/bin"
cp -a squashfs-root "$out/opt/actual"
chmod -R u+w "$out/opt/actual"
printf '#!/bin/sh\nexec "%s/opt/actual/AppRun" "$@"\n' "$out" > "$out/bin/actual"
chmod 755 "$out/bin/actual"
install -D "$out/opt/actual/actual.desktop" \
  "$out/share/applications/actual.desktop"
sed -i 's|^Exec=.*|Exec=actual %U|' "$out/share/applications/actual.desktop"
for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256 512x512; do
  icon="$out/opt/actual/usr/share/icons/hicolor/$size/apps/actual.png"
  if [ -f "$icon" ]; then
    install -D "$icon" "$out/share/icons/hicolor/$size/apps/actual.png"
  fi
done'''
  )
)

nix_actual_client = package(
  name='actual-client',
  version='26.12.0',
  source=origin(
    name='Actual-linux-x86_64.AppImage',
    sha256='1zcdg2q2jjnxbhzg6j46m31k0szv231imaygan91m4igmflkvb4v',
    url=(
      'https://github.com/actualbudget/actual/releases/download/'
      'v26.12.0/Actual-linux-x86_64.AppImage'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Super fast privacy-focused app for managing your finances',
  home_page='https://actualbudget.org/',
  license='MIT',
)
