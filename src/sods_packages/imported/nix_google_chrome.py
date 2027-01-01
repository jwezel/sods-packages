# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt Debian package in a large stdenv closure (gtk3,
# gtk4, gettext, gstreamer, ffmpeg, compilers) used to compute an RPATH for the
# downloaded browser binaries.  Unpack the same upstream .deb directly and
# install the wrapper and desktop entries instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/google-chrome-unpacked"
mkdir -p "$unpacked" "$out/bin" "$out/share"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/opt/." "$out/share/"
cp -a "$unpacked/usr/share/." "$out/share/"
rm -f "$out/share/google/chrome/libvulkan.so.1"
for desktop in \
  "$out/share/applications/com.google.Chrome.desktop" \
  "$out/share/applications/google-chrome.desktop"; do
  if [ -f "$desktop" ]; then
    sed -i "s|/usr/bin/google-chrome-stable|$out/bin/google-chrome-stable|g" "$desktop"
  fi
done
cat > "$out/bin/google-chrome-stable" <<EOF
#!/bin/sh
exec "$out/share/google/chrome/google-chrome" \\
  --simulate-outdated-no-au='Tue, 31 Dec 2099 23:59:59 GMT' "\$@"
EOF
chmod 755 "$out/bin/google-chrome-stable"
ln -sf google-chrome-stable "$out/bin/google-chrome"
chmod -R u+w "$out"'''
  )
)

nix_google_chrome = package(
  name='google-chrome',
  version='159.0.8154.107',
  source=origin(
    name='google-chrome-stable_159.0.8154.107-1_amd64.deb',
    sha256='1cjzd0j285zx00jp92fb8hxdlc2nvb7zzjklzhb1b97mkj2wr87b',
    url='https://dl.google.com/linux/chrome/deb/pool/main/g/google-chrome-stable/google-chrome-stable_159.0.8154.107-1_amd64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Freeware web browser developed by Google',
  home_page='https://www.google.com/chrome/browser/',
  license='LicenseRef-nixos-unfree',
)
