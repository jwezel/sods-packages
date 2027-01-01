# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_p7zip import nix_p7zip

# Nixpkgs exposes svp as a source-less buildFHSEnv wrapper around svp-dist,
# which downloads the upstream release installer and carves its embedded 7z
# archives out of svp4-linux.run.  SODS has no FHS environment builder, so
# fetch the same release, extract it with p7zip and install the bundle tree,
# icons, launcher and desktop entry directly.
_UNPACK = Shell(
  Text(
    r'''set -eu
mkdir -p installer
tar xf "$src"
pattern=$(printf '7z\274\257\047\034')
LANG=C grep --only-matching --byte-offset --binary --text "$pattern" \
  svp4-linux.run |
  cut -f1 -d: |
  while read -r ofs; do
    dd if=svp4-linux.run bs=1M iflag=skip_bytes status=none skip="$ofs" \
      of="installer/bin-$ofs.7z"
  done'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/opt"
for archive in installer/*.7z; do
  [ -e "$archive" ] || continue
  7za -bd -bb0 -y x -o"$out/opt/" "$archive" >/dev/null 2>&1 || true
done
for size in 32 48 64 128; do
  icon="$out/opt/svp-manager4-$size.png"
  if [ -f "$icon" ]; then
    mkdir -p "$out/share/icons/hicolor/${size}x${size}/apps"
    mv "$icon" "$out/share/icons/hicolor/${size}x${size}/apps/svp-manager4.png"
  fi
done
rm -f "$out/opt/add-menuitem.sh" "$out/opt/remove-menuitem.sh"
mkdir -p "$out/bin" "$out/share/applications"
cat > "$out/bin/SVPManager" <<EOF
#!/bin/sh
export LD_LIBRARY_PATH="$out/opt/libs\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}"
exec "$out/opt/SVPManager" "\$@"
EOF
chmod 755 "$out/bin/SVPManager"
cat > "$out/share/applications/svp-manager4.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=SVP 4 Linux
GenericName=Real time frame interpolation
Exec=$out/bin/SVPManager %f
Icon=svp-manager4
Terminal=false
StartupNotify=true
Categories=AudioVideo;Player;Video;
MimeType=video/x-msvideo;video/x-matroska;video/webm;video/mpeg;video/mp4;
EOF'''
  )
)

nix_svp = package(
  name='svp',
  version='4.7.305',
  source=origin(
    name='svp4-linux.4.7.305.tar.bz2',
    sha256='sha256-PWAcm/hIA4JH2QtJPP+gSJdJLRdfdbZXIVdWELazbxQ=',
    url='https://www.svp-team.com/files/svp4-linux.4.7.305.tar.bz2',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(nix_p7zip,),
  impure_host_toolchain=True,
  license_free=False,
  synopsis=(
    'SmoothVideo Project 4 (SVP4) converts any video to 60 fps (and even '
    'higher) and performs this in real time right in your favorite video '
    'player'
  ),
  home_page='https://www.svp-team.com/wiki/SVP:Linux',
  license='LicenseRef-nixos-unfree',
)
