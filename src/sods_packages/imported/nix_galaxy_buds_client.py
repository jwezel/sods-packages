# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds galaxy-buds-client from source with buildDotnetModule and a
# 290-node NuGet/SDK dependency graph, above the importer limit.  Upstream
# publishes a self-contained linux-x64 portable bundle for the same release,
# so install that executable directly and wrap it for the desktop environment.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/libexec/galaxy-buds-client" "$out/bin" \
  "$out/share/applications" "$out/share/icons/hicolor/256x256/apps"
python3 -m zipfile -e "$src" "$out/libexec/galaxy-buds-client"
chmod 755 "$out/libexec/galaxy-buds-client/GalaxyBudsClient"
printf '#!/bin/sh\ndir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)/libexec/galaxy-buds-client\nLD_LIBRARY_PATH="$dir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\nexport LD_LIBRARY_PATH\nexec "$dir/GalaxyBudsClient" "$@"\n' \
  > "$out/bin/GalaxyBudsClient"
chmod 755 "$out/bin/GalaxyBudsClient"
icon=$(printf '%s\n' "${SODS_SOURCES:-}" |
  sed -n 's/^galaxy-buds-client-icon\.png=//p' | head -n 1)
if [ -n "$icon" ] && [ -f "$icon" ]; then
  install -Dm444 "$icon" \
    "$out/share/icons/hicolor/256x256/apps/GalaxyBudsClient.png"
fi
cat > "$out/share/applications/galaxy-buds-client.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Galaxy Buds Client
GenericName=Galaxy Buds Client
Comment=Unofficial Galaxy Buds Manager
Exec=GalaxyBudsClient
Icon=GalaxyBudsClient
Categories=Settings;
StartupNotify=true
EOF'''
  )
)

nix_galaxy_buds_client = package(
  name='galaxy-buds-client',
  version='5.2.1',
  source=origin(
    name='GalaxyBudsClient_linux-amd64_portable.zip',
    sha256='sha256-/UleYfAQAvS0LvGFTBSVX67gW2fbVuCcj+CtLyItQTQ=',
    url=(
      'https://github.com/timschneeb/GalaxyBudsClient/releases/download/'
      '5.2.1/GalaxyBudsClient_linux-amd64_portable.zip'
    ),
  ),
  sources=(
    origin(
      name='galaxy-buds-client-icon.png',
      sha256='sha256-FXg60Ba0/FA5VFbai9SDhEFYL1OUoHMcADj9xpIonVE=',
      url=(
        'https://raw.githubusercontent.com/timschneeb/GalaxyBudsClient/'
        '5.2.1/GalaxyBudsClient/Resources/icon.png'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Unofficial Galaxy Buds Manager',
  home_page='https://github.com/timschneeb/GalaxyBudsClient',
  license='GPL-3.0-only',
)
