# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the upstream Lightworks .deb in a buildFHSEnv with no
# top-level source, and SODS has no FHS environment builder.  Install the
# upstream Debian package directly, keeping its bundled runtime libraries
# beside the binary, and launch it through a small wrapper that points at the
# store output.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/lightworks-unpacked"
mkdir -p "$unpacked" "$out/bin"
dpkg-deb -x "$src" "$unpacked"
sed -i "s|/usr/lib/lightworks|$out/lib/lightworks|g" \
  "$unpacked/usr/bin/lightworks"
install -Dm755 "$unpacked/usr/bin/lightworks" "$out/bin/lightworks"
cp -a "$unpacked/usr/lib" "$out/"
cp -a "$unpacked/usr/share" "$out/share"
chmod -R u+w "$out"
rm -f "$out/share/doc/lightworks/changelog.Debian.gz"
cat > "$out/lib/lightworks/fonts.conf" <<EOF
<?xml version='1.0'?>
<!DOCTYPE fontconfig SYSTEM 'urn:fontconfig:fonts.dtd'>
<fontconfig>
    <dir>$out/share/fonts/truetype</dir>
    <include>/etc/fonts/fonts.conf</include>
</fontconfig>
EOF
mv "$out/lib/lightworks/ntcardvt" "$out/lib/lightworks/ntcardvt.real"
cat > "$out/lib/lightworks/ntcardvt" <<EOF
#!/bin/sh
export LD_LIBRARY_PATH="$out/lib/lightworks\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}"
export FONTCONFIG_FILE="$out/lib/lightworks/fonts.conf"
exec "$out/lib/lightworks/ntcardvt.real" "\$@"
EOF
chmod 755 "$out/lib/lightworks/ntcardvt"
desktop="$out/share/applications/lightworks.desktop"
if [ -f "$desktop" ]; then
  sed -i \
    -e "s|^Exec=.*|Exec=$out/bin/lightworks|" \
    -e "s|^Icon=.*|Icon=$out/share/lightworks/Icons/App.png|" \
    "$desktop"
fi'''
  )
)

nix_lightworks = package(
  name='lightworks',
  version='2025.2',
  source=origin(
    name='Lightworks-2025.2-56356.deb',
    sha256='sha256-MQsXl10I85qHiOosBEpdrLPq3iIiFlzumQv2R2sXNn8=',
    url='https://cdn.lwks.com/releases/2025.2/Lightworks-2025.2-56356.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Professional Non-Linear Video Editor',
  home_page='https://www.lwks.com/',
  license='LicenseRef-nixos-unfree',
)
