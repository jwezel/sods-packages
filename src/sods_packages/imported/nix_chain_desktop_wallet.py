# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_squashfs_tools import nix_squashfs_tools

_INSTALL = Text(r'''set -eu
input_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
$SODS_INPUTS
EOF
  return 1
}
squashfs_path=$(input_path squashfs-tools)
if [ -z "$squashfs_path" ]; then
  echo "chain-desktop-wallet: missing squashfs-tools input" >&2
  exit 1
fi
export PATH="$squashfs_path/bin:$PATH"
offset=$(LC_ALL=C readelf -h "$src" | awk 'NR==13{e_shoff=$5} NR==18{e_shentsize=$5} NR==19{e_shnum=$5} END{print e_shoff+e_shentsize*e_shnum}')
unsquashfs -q -no-xattrs -d extracted -o "$offset" "$src"
chmod -R u+w extracted
mkdir -p "$out/lib/chain-desktop-wallet" "$out/bin" \
  "$out/share/applications" "$out/share/icons/hicolor/512x512/apps"
cp -a extracted/. "$out/lib/chain-desktop-wallet/"
ln -s ../lib/chain-desktop-wallet/AppRun "$out/bin/chain-desktop-wallet"
if [ -f extracted/chain-desktop-wallet.desktop ]; then
  cp extracted/chain-desktop-wallet.desktop \
    "$out/share/applications/chain-desktop-wallet.desktop"
  sed -i \
    -e 's|^Exec=AppRun --no-sandbox %U$|Exec=chain-desktop-wallet %U|' \
    "$out/share/applications/chain-desktop-wallet.desktop"
fi
if [ -f extracted/chain-desktop-wallet.png ]; then
  cp extracted/chain-desktop-wallet.png \
    "$out/share/icons/hicolor/512x512/apps/chain-desktop-wallet.png"
fi
''')

nix_chain_desktop_wallet = package(
  name='chain-desktop-wallet',
  version='1.5.1',
  source=origin(
    name='chain-desktop-wallet-1.5.1-extracted',
    sha256='1wswgd2cyxcq323v85bmcza6gz79w68rgjj4r1cpv0wvlr9lqwkm',
    url='https://github.com/crypto-com/chain-desktop-wallet/releases/download/v1.5.1/Crypto.com-DeFi-Desktop-Wallet-1.5.1.AppImage',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    nix_squashfs_tools,
  ),
  impure_host_toolchain=True,
  synopsis='Crypto.org Chain desktop wallet (Beta)',
  home_page='https://github.com/crypto-com/chain-desktop-wallet',
  license='Apache-2.0',
)
