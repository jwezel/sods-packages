# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs exposes ncalayer as a source-less buildFHSEnv wrapper around an
# internal ``ncalayer-unwrapped`` derivation whose fetchurl source (an
# upstream zip with a bundled JRE) is not visible on the top-level attribute.
# SODS has no FHS environment builder, so fetch the same zip and install the
# bundle with a launcher equivalent to the recipe's ncalayer-run.sh.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/ncalayer" "$out/bin" "$out/share/pixmaps" \
  "$out/share/applications"
cp -a additions ncalayer.sh "$out/share/ncalayer/"
chmod -R u+w "$out/share/ncalayer"
cp "$out/share/ncalayer/additions/ncalayer.png" "$out/share/pixmaps/ncalayer.png"
chmod 755 \
  "$out/share/ncalayer/ncalayer.sh" \
  "$out/share/ncalayer/additions/showSettings" \
  "$out/share/ncalayer/additions/showBundleManager" \
  "$out/share/ncalayer/additions/jre8_ncalayer/bin/"*

cat > "$out/bin/ncalayer" <<'LAUNCHER'
#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
app="$root/share/ncalayer"
jre="$app/additions/jre8_ncalayer"

export JAVA_HOME="$jre"
export PATH="$JAVA_HOME/bin:$PATH"
export GDK_BACKEND=x11
export _JAVA_AWT_WM_NONREPARENTING=1
export _JAVA_OPTIONS="-Djdk.gtk.version=2 -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true${_JAVA_OPTIONS:+ $_JAVA_OPTIONS}"
export LD_LIBRARY_PATH="$jre/lib/amd64:$jre/lib/amd64/jli${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

JAVA_ARGS="-Dsun.security.smartcardio.library=/usr/lib/libpcsclite.so.1"

show_help() {
  echo "Usage: ncalayer [OPTION]"
  echo "NCALayer provides digital signature (EDS) capabilities for Kazakhstan government web portals."
  echo ""
  echo "Options:"
  echo "  -h, --help       Show this help message"
  echo "  --run            Run NCALayer in the background if not already running"
  echo "  --settings       Open NCALayer configuration settings"
  echo "  --bundle-manager Open NCALayer bundle manager"
  echo "  --stop           Stop NCALayer execution"
  echo "  --restart        Restart NCALayer"
  echo ""
  echo "Running without options will start NCALayer in the foreground."
}

wait_for_server() {
  timeout=60
  while ! (echo > /dev/tcp/127.0.0.1/13579) >/dev/null 2>&1; do
    sleep 0.5
    timeout=$((timeout - 1))
    if [ "$timeout" -le 0 ]; then
      echo "Error: Timed out waiting for NCALayer socket (127.0.0.1:13579)." >&2
      exit 1
    fi
  done
}

start_background() {
  if ! pgrep -f "ncalayer.sh" >/dev/null; then
    java "$JAVA_ARGS" -jar "$app/ncalayer.sh" >/dev/null 2>&1 &
  fi
}

case "${1:-}" in
  -h|--help)
    show_help
    exit 0
    ;;
  --run)
    if pgrep -f "ncalayer.sh" >/dev/null; then
      echo "NCALayer is already running. You can use --stop or --restart."
      exit 1
    fi
    java "$JAVA_ARGS" -jar "$app/ncalayer.sh" >/dev/null 2>&1 &
    ;;
  --settings)
    start_background
    wait_for_server
    "$app/additions/showSettings"
    ;;
  --bundle-manager)
    start_background
    wait_for_server
    "$app/additions/showBundleManager"
    ;;
  --stop)
    pkill -f "ncalayer.sh" || true
    exit 0
    ;;
  --restart)
    pkill -f "ncalayer.sh" || true
    while (echo > /dev/tcp/127.0.0.1/13579) >/dev/null 2>&1; do sleep 0.5; done
    java "$JAVA_ARGS" -jar "$app/ncalayer.sh" >/dev/null 2>&1 &
    ;;
  "")
    java "$JAVA_ARGS" -jar "$app/ncalayer.sh"
    ;;
  *)
    echo "Unknown option: $1" >&2
    show_help
    exit 1
    ;;
esac
LAUNCHER
chmod 755 "$out/bin/ncalayer"

cat > "$out/share/applications/ncalayer.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=NCALayer
GenericName=Digital Signature Client
Comment=NCALayer digital signature application (Kazakhstan)
Exec=ncalayer --run
Icon=ncalayer
Terminal=false
Categories=Network;RemoteAccess;
DESKTOP
cat > "$out/share/applications/ncalayer-settings.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=NCALayer Settings
GenericName=NCALayer Configuration
Comment=Open NCALayer configuration window
Exec=ncalayer --settings
Icon=ncalayer
Terminal=false
Categories=Settings;Network;
DESKTOP
cat > "$out/share/applications/ncalayer-bundle-manager.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=NCALayer Bundle Manager
GenericName=NCALayer Modules
Comment=Manage NCALayer plugins and modules
Exec=ncalayer --bundle-manager
Icon=ncalayer
Terminal=false
Categories=Settings;Network;
DESKTOP'''
  )
)

nix_ncalayer = package(
  name='ncalayer',
  version='1.4',
  source=origin(
    name='ncalayer.zip',
    sha256='1jv1cjpvrmz4ivpm8ah3gwwzq2gs1l8ldi0idzbhfqg5dw97rx1i',
    url='https://ncl.pki.gov.kz/images/NCALayer/ncalayer.zip',
    urls=(
      'https://web.archive.org/web/20260709073222/'
      'https://ncl.pki.gov.kz/images/NCALayer/ncalayer.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  native_inputs=(nix_unzip,),
  impure_host_toolchain=True,
  synopsis='Digital signature client for Kazakhstan government portals',
  home_page='https://ncl.pki.gov.kz/eng/',
  license='Unfree',
)
