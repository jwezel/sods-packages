# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# Reuse the compact yquake2 engine built for yquake2-ctf so this wrapper does
# not pull the full SDL3/curl dependency graph.
from sods_packages.imported.nix_yquake2_ctf import _yquake2 as _yquake2_engine

_BUILD = Shell(
  Text(
    'make -j"${SODS_JOBS:-1}" '
    'CFLAGS="-O2 -Wall -pipe -fomit-frame-pointer -std=gnu17"'
  )
)

_INSTALL = Shell(
  Text('''set -eu
mkdir -p "$out/lib/yquake2/xatrix"
cp release/* "$out/lib/yquake2/xatrix/"
yquake2_path=$(printf '%s\\n' "${SODS_INPUTS:-}" | sed -n 's/^yquake2=//p' | head -n 1)
if [ -z "$yquake2_path" ]; then
  echo 'yquake2-the-reckoning: yquake2 input is missing' >&2
  exit 1
fi
mkdir -p "$out/bin"
for prog in yquake2 yq2ded; do
  case "$prog" in
    yquake2) launcher="yquake2-the-reckoning" ;;
    yq2ded) launcher="yq2ded-the-reckoning" ;;
  esac
  printf '#!/bin/sh\\nexec "%s/bin/%s" +set game xatrix "$@"\\n' "$yquake2_path" "$prog" > "$out/bin/$launcher"
  chmod 755 "$out/bin/$launcher"
done
if [ -f "$yquake2_path/share/icons/hicolor/512x512/apps/yamagi-quake2.png" ]; then
  install -Dm644 "$yquake2_path/share/icons/hicolor/512x512/apps/yamagi-quake2.png" "$out/share/icons/hicolor/512x512/apps/yamagi-quake2.png"
fi
install -d "$out/share/applications"
cat > "$out/share/applications/xatrix.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=xatrix
Exec=yquake2-the-reckoning
Icon=yamagi-quake2
Comment='The Reckoning' for Yamagi Quake II
Categories=Game;Shooter;
EOF
''')
)

nix_yquake2_the_reckoning = package(
  name='yquake2-the-reckoning',
  version='8.70',
  source=origin(
    name='xatrix-XATRIX_2_17',
    sha256='010b0470bi1m6b7c0p8lr0jh34ynric03babg9rzwd7r0nqbrxmj',
    url='https://github.com/yquake2/xatrix/archive/XATRIX_2_17.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('bootstrap')
  .skip('configure')
  .skip('check')
  .replace('build', (_BUILD,))
  .replace('install', (_INSTALL,)),
  inputs=(_yquake2_engine,),
  impure_host_toolchain=True,
  synopsis="'The Reckoning' for Yamagi Quake II",
  home_page='https://www.yamagi.org/quake2/',
  license='unfree',
)
