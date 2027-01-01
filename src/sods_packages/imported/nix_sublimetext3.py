# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_libx11 import nix_libx11
from sods_packages.imported.nix_patchelf import nix_patchelf

# Nixpkgs' sublime3 is an outer wrapper around a nested binary derivation, so
# the wrapper has no source of its own.  Fetch the upstream tarball the inner
# derivation uses, install the bundle, and relink the bundled binaries against
# the SODS X11 input.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/share/applications"
cp -a . "$out"/
patchelf_bin=
rpath=
while IFS='=' read -r name path; do
  case "$name" in
    patchelf) patchelf_bin=$path/bin/patchelf ;;
    libx11) rpath=${rpath:+$rpath:}$path/lib ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -n "$patchelf_bin" ] && [ -n "$rpath" ]; then
  for binary in sublime_text plugin_host crash_reporter; do
    "$patchelf_bin" --set-rpath "$rpath" "$out/$binary"
  done
fi
ln -s ../sublime_text "$out/bin/sublime_text"
ln -s ../sublime_text "$out/bin/subl"
ln -s ../sublime_text "$out/bin/sublime"
ln -s ../sublime_text "$out/bin/sublime3"
if [ -f "$out/sublime_text.desktop" ]; then
  sed -i "s,/opt/sublime_text/sublime_text,$out/bin/sublime_text,g" \
    "$out/sublime_text.desktop"
  mv "$out/sublime_text.desktop" "$out/share/applications/"
fi
if [ -d "$out/Icon" ]; then
  for directory in "$out"/Icon/*; do
    [ -d "$directory" ] || continue
    size=$(basename "$directory")
    mkdir -p "$out/share/icons/hicolor/$size/apps"
    cp -a "$directory"/* "$out/share/icons/hicolor/$size/apps/"
  done
fi'''
  )
)

nix_sublimetext3 = package(
  name='sublimetext3',
  version='3211',
  source=origin(
    name='sublime_text_3_build_3211_x64.tar.bz2',
    sha256='1vkldmimyjhbgplcd6r27gvk64rr7cparfd44hy6qdyzwsjqqg0b',
    url=(
      'https://download.sublimetext.com/'
      'sublime_text_3_build_3211_x64.tar.bz2'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_libx11,
    nix_patchelf,
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Sophisticated text editor for code, markup and prose',
  home_page='https://www.sublimetext.com/',
  license='LicenseRef-nixos-unfree',
)
