# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.core.values import Map
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_squashfs_tools import nix_squashfs_tools

_DESKTOP_ENTRY = Text('''[Desktop Entry]
Type=Application
Name=appimage-run
GenericName=AppImage runner
Exec=appimage-run
NoDisplay=true
Terminal=false
Categories=PackageManager;Utility;
MimeType=application/vnd.appimage;application/x-iso9660-appimage;
''')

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
  echo "appimage-run: missing runtime input" >&2
  exit 1
fi
mkdir -p "$out/bin" "$out/share/applications"
sed \
  -e '1s|^#!.*|#!/usr/bin/env bash|' \
  -e "s|@path@|$squashfs_path/bin|g" \
  -e 's#pv "\$src" | bsdtar -x -C "\$out" -f -#echo "Type 1 AppImages are not supported" >\&2; exit 1#' \
  "$src" > "$out/bin/appimage-run"
chmod +x "$out/bin/appimage-run"
printf '%s' "$SODS_DESKTOP_ENTRY" > "$out/share/applications/appimage-run.desktop"
''')

nix_appimage_run = package(
  name='appimage-run',
  version='0',
  source=origin(
    name='appimage-exec.sh',
    sha256='01qmkvcz838japgznqhp4gpigz962f3vm0p0cnrmwagpny35a57f',
    url='https://raw.githubusercontent.com/NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/pkgs/build-support/appimage/appimage-exec.sh',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    nix_squashfs_tools,
  ),
  env=Map.of(SODS_DESKTOP_ENTRY=_DESKTOP_ENTRY),
  impure_host_toolchain=True,
  synopsis='Program to run and manage AppImages',
  home_page='https://appimage.org/',
  license='MIT',
)
