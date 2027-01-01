# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt upstream .deb in a buildFHSEnv wrapper, so the
# root attribute exposes no fetchable source.  Install the upstream Debian
# package directly and point its desktop entry at the store output.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/bitcomet-unpacked"
mkdir -p "$unpacked" "$out"
dpkg-deb -x "$src" "$unpacked"
desktop="$unpacked/usr/share/applications/com.bitcomet.BitComet.desktop"
if [ -f "$desktop" ]; then
  sed -i \
    -e '/^Version=/d' \
    -e '/^Comment=/d' \
    -e "s|^Exec=.*|Exec=$out/bin/BitComet|" \
    -e "s|^Icon=.*|Icon=$out/usr/share/icons/hicolor/512x512/apps/bitcomet.png|" \
    "$desktop"
fi
rm -f "$unpacked/usr/share/applications/bitcomet.desktop"
cp -a "$unpacked/usr" "$out/usr"
mkdir -p "$out/bin"
ln -sf "$out/usr/bin/bitcometd" "$out/bin/bitcometd"
ln -sf "$out/usr/bin/BitComet" "$out/bin/BitComet"
chmod -R u+w "$out"'''
  )
)

nix_bitcomet = package(
  name='bitcomet',
  version='2.23.1',
  source=origin(
    name='BitComet-2.23.1-x86_64.deb',
    sha256='sha256-dPU4CQKopdJKUBkK8Zx9dAdD3ZtJVdrZc3dj2x2pCEc=',
    url='https://download.bitcomet.com/linux/x86_64/BitComet-2.23.1-x86_64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='BitTorrent download client',
  home_page='https://www.bitcomet.com',
  license='LicenseRef-nixos-unfree',
)
