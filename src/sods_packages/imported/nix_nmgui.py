# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_nmcli import nix_nmcli
from sods_packages.imported.nix_nmgui_deps import nix_nmgui_deps

# nmgui is a pure-Python GTK 4 application without Python packaging metadata.
# Nixpkgs fixes the malformed source hash in its recipe (the published hash
# carries a stray suffix); use the real recursive hash for the upstream tag
# archive and install the app tree plus a launcher wrapping the Ubuntu-provided
# GTK 4/PyGObject runtime and the SODS nmcli package.
_INSTALL = Shell(
  Text(
    r'''set -eu
deps=
nmcli=
while IFS='=' read -r name path; do
  case "$name" in
    nmgui-deps) deps=$path ;;
    nmcli) nmcli=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$deps" ]; then
  echo 'nmgui: missing nmgui-deps input' >&2
  exit 1
fi
if [ -z "$nmcli" ]; then
  echo 'nmgui: missing nmcli input' >&2
  exit 1
fi
nmcli_site=$(find "$nmcli" -type d \( -name site-packages -o -name dist-packages \) 2>/dev/null | head -n 1)
if [ -z "$nmcli_site" ]; then
  echo 'nmgui: cannot locate nmcli Python modules' >&2
  exit 1
fi
mkdir -p "$out/opt/nmgui" "$out/bin" "$out/share/applications"
cp -r app "$out/opt/nmgui/"
{
  printf '%s\n' '#!/bin/sh'
  printf 'deps=%s\n' "$deps"
  printf 'export LD_LIBRARY_PATH="%s/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$deps"
  printf 'export GI_TYPELIB_PATH="%s/lib/girepository-1.0${GI_TYPELIB_PATH:+:$GI_TYPELIB_PATH}"\n' "$deps"
  printf 'export PYTHONPATH="%s/opt/nmgui/app:%s:%s/lib/python3/dist-packages${PYTHONPATH:+:$PYTHONPATH}"\n' "$out" "$nmcli_site" "$deps"
  printf 'export XDG_DATA_DIRS="%s/share:%s/share${XDG_DATA_DIRS:+:$XDG_DATA_DIRS}"\n' "$out" "$deps"
  printf 'export GSETTINGS_SCHEMA_DIR="%s/share/glib-2.0/schemas"\n' "$deps"
  printf 'export PATH="%s/bin:$PATH"\n' "$deps"
  printf 'exec /usr/bin/python3 "%s/opt/nmgui/app/main.py" "$@"\n' "$out"
} > "$out/bin/nmgui"
chmod 755 "$out/bin/nmgui"
cat > "$out/share/applications/nmgui.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=NM GUI
Comment=GTK4-based Network Manager GUI using nmcli
Exec=nmgui
Icon=network-wireless-symbolic
Terminal=false
Categories=Network;GTK;
StartupNotify=true
DESKTOP'''
  )
)

nix_nmgui = package(
  name='nmgui',
  version='1.0.0',
  source=origin(
    name='source',
    sha256='03igkk83214d0c4y38027ivp22d7xrzi1vc0sx6jxwb08giyfbqx',
    url='https://github.com/s-adi-dev/nmgui/archive/refs/tags/v1.0.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(nix_nmgui_deps, nix_nmcli),
  impure_host_toolchain=True,
  synopsis='Python library for interacting with NetworkManager CLI',
  home_page='https://github.com/s-adi-dev/nmgui',
  license='GPL-3.0-or-later',
)
