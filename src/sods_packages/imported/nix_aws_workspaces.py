# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes aws-workspaces as a source-less buildFHSEnv wrapper around
# the workspacesclient recipe, which fetches an Ubuntu .deb.  SODS has no FHS
# environment builder, so install the .deb payload directly and launch the
# client with the bundled runtime paths.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/workspacesclient-unpacked"
mkdir -p "$unpacked" "$out"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/." "$out/"
chmod -R u+w "$out"

# Collect the bundled GSettings schemas and compile them so GSettings can
# find both the application and GTK file chooser schemas.
mkdir -p "$out/share/glib-2.0/schemas"
if [ -d "$out/share/workspacesclient/schemas" ]; then
  cp -a "$out/share/workspacesclient/schemas/." \
    "$out/share/glib-2.0/schemas/"
fi
if command -v glib-compile-schemas >/dev/null 2>&1; then
  glib-compile-schemas "$out/share/glib-2.0/schemas" 2>/dev/null || true
  if [ -d "$out/share/workspacesclient/schemas" ]; then
    glib-compile-schemas "$out/share/workspacesclient/schemas" \
      2>/dev/null || true
  fi
fi

# The Debian session launcher assumes a /usr prefix; resolve the installation
# prefix from its own location instead.
libdir="$out/lib/x86_64-linux-gnu/workspacesclient"
sed -i \
  -e '2i\
root=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)' \
  -e 's|^basedir=/usr$|basedir="$root"|' \
  -e 's|^sysconfdir=/etc$|sysconfdir="$root/etc"|' \
  "$libdir/workspacesclientdcv"

# Wrap the main client so it uses the bundled libraries, GIO modules,
# GStreamer plugins and schemas.
mkdir -p "$out/libexec"
mv "$out/bin/workspacesclient" "$out/libexec/workspacesclient"
cat > "$out/bin/workspacesclient" <<'WRAPPER'
#!/bin/sh
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
libdir="$root/lib/x86_64-linux-gnu/workspacesclient"
export LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export DCV_LIBEXEC_DIR="$libdir"
export DCV_DATA_DIR="$root/share/workspacesclient"
export GIO_EXTRA_MODULES="$libdir/gio/modules"
export GST_PLUGIN_SCANNER="$libdir/gst-plugin-scanner"
export GST_PLUGIN_SYSTEM_PATH="$libdir/gstreamer-1.0"
export GTK_PATH="$libdir"
export PANGO_LIBDIR="$libdir"
export GDK_PIXBUF_MODULE_FILE="$libdir/gdk-pixbuf-2.0/2.10.0/loaders.cache"
export GSETTINGS_SCHEMA_DIR="$root/share/glib-2.0/schemas"
export DCV_SASL_PLUGIN_DIR="$libdir/sasl2"
export XDG_DATA_DIRS="$root/share${XDG_DATA_DIRS:+:$XDG_DATA_DIRS}"
exec "$root/libexec/workspacesclient" "$@"
WRAPPER
chmod 755 "$out/bin/workspacesclient"'''
  )
)

nix_aws_workspaces = package(
  name='aws-workspaces',
  version='2026.0.5677-1',
  source=origin(
    name='workspacesclient_2026.0.5677-1_amd64.ubuntu2404.deb',
    sha256='1623s01l1jyn2mdijgaaxwlz6iclab904nv1iclb500d00sx4mnp',
    url=(
      'https://d3nt0h4h6pmmc4.cloudfront.net/ubuntu/dists/noble/main/'
      'binary-amd64/'
      'workspacesclient_2026.0.5677-1_amd64.ubuntu2404.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis=(
    'Client for Amazon WorkSpaces, a managed, secure Desktop-as-a-Service '
    '(DaaS) solution'
  ),
  home_page='https://clients.amazonworkspaces.com',
  license='LicenseRef-nixos-unfree',
)
