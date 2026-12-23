# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_blueprint_compiler import nix_blueprint_compiler
from sods_packages.imported.nix_glib import nix_glib

# Alpaca's Meson build only compiles Blueprint UI files and GResources;
# the 2068-package Nix dependency graph pulls in the Python runtime and
# the full GTK/WebKit closure.  Build the app with the Blueprint
# compiler, GLib resource tools and gettext's msgfmt, and skip the
# post-install cache updates that need gtk-update-icon-cache and
# update-desktop-database.

_PATCH = Shell(
  Text(
    r'''/usr/bin/python3 - <<'PY'
import pathlib
import re

meson = pathlib.Path('meson.build')
text = meson.read_text(encoding='utf-8')
text = re.sub(r'gnome\.post_install\([^)]*\)', '', text, flags=re.S)
meson.write_text(text, encoding='utf-8')

data = pathlib.Path('data/meson.build')
text = data.read_text(encoding='utf-8')
text = text.replace(
  "find_program('appstreamcli', required: true, disabler: false)",
  "find_program('appstreamcli', required: false, disabler: false)",
)
data.write_text(text, encoding='utf-8')
PY'''
  )
)

_GETTEXT_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/gettext"
mkdir -p "$unpacked" "$out/bin" "$out/lib"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/lib/x86_64-linux-gnu/." "$out/lib/"
cp -a "$unpacked/usr/bin/msgfmt" "$out/lib/msgfmt-real"
cat > "$out/bin/msgfmt" <<'WRAPPER'
#!/bin/sh
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
export LD_LIBRARY_PATH="$root/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$root/lib/msgfmt-real" "$@"
WRAPPER
chmod 755 "$out/bin/msgfmt"'''
  )
)

nix_alpaca_gettext_tools = package(
  name='gettext-tools',
  version='0.21',
  source=origin(
    name='gettext_0.21-14ubuntu2_amd64.deb',
    sha256='1iipp5spdck1jfidvb278lmwr3qccjmk0mvx160058kx1ixs2f2k',
    url='https://archive.ubuntu.com/ubuntu/pool/main/g/gettext/'
    + 'gettext_0.21-14ubuntu2_amd64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_GETTEXT_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='GNU internationalization utilities for Alpaca builds',
  home_page='https://www.gnu.org/software/gettext/',
  license='GPL-2.0-or-later',
)

_ALPACA_PHASES = meson_build_system.phases.after(
  'unpack',
  Phase('prepare', (_PATCH,)),
)

nix_alpaca = package(
  name='alpaca',
  version='9.2.5',
  source=origin(
    name='source',
    sha256='1lcifa8mmgzqad8l9616d8rj6fk6fjm3j2xy0rbvk2f66icg39ml',
    url='https://github.com/Jeffser/Alpaca/archive/refs/tags/9.2.5.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=meson_build_system,
  phases=_ALPACA_PHASES,
  inputs=(
    nix_blueprint_compiler,
    nix_glib,
    nix_alpaca_gettext_tools,
  ),
  impure_host_toolchain=True,
  synopsis='Ollama client made with GTK4 and Adwaita',
  home_page='https://jeffser.com/alpaca',
  license='GPL-3.0-or-later',
)
