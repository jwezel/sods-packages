# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_apostrophe_deps import nix_apostrophe_deps

# Apostrophe ships pure Python code and data; meson only checks the GTK 4 and
# libadwaita pkg-config modules.  Ubuntu 24.04 provides the same runtime
# libraries, GObject introspection data and Python modules through the
# apostrophe-deps package, avoiding the 1213-node Nixpkgs GTK closure.
_WRAP_INSTALL = Shell(
  Text(
    r'''set -eu
meson install -C build
deps=
while IFS='=' read -r name path; do
  if [ "$name" = apostrophe-deps ]; then deps=$path; fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$deps" ]; then
  echo 'apostrophe: missing apostrophe-deps input' >&2
  exit 1
fi
mkdir -p "$out/libexec"
mv "$out/bin/apostrophe" "$out/libexec/apostrophe"
chmod 755 "$out/libexec/apostrophe"
{
  printf '%s\n' '#!/bin/sh'
  printf 'deps=%s\n' "$deps"
  printf 'export LD_LIBRARY_PATH="%s/lib:$deps/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$out"
  printf 'export GI_TYPELIB_PATH="$deps/lib/girepository-1.0${GI_TYPELIB_PATH:+:$GI_TYPELIB_PATH}"\n'
  printf 'site=$(find "%s" -type d \\( -name site-packages -o -name dist-packages \\) 2>/dev/null | tr "\\n" ":")\n' "$out"
  printf 'export PYTHONPATH="$site$deps/lib/python3/dist-packages${PYTHONPATH:+:$PYTHONPATH}"\n'
  printf 'export XDG_DATA_DIRS="%s/share:$deps/share${XDG_DATA_DIRS:+:$XDG_DATA_DIRS}"\n' "$out"
  printf 'export GSETTINGS_SCHEMA_DIR="%s/share/glib-2.0/schemas"\n' "$out"
  printf 'export PATH="$deps/bin:$PATH"\n'
  printf 'exec /usr/bin/python3 "%s/libexec/apostrophe" "$@"\n' "$out"
} > "$out/bin/apostrophe"
chmod 755 "$out/bin/apostrophe"'''
  )
)

nix_apostrophe = package(
  name='apostrophe',
  version='3.4',
  source=origin(
    name='source',
    sha256='1qndv40vvlzgyybhg30130v8b8zazddqjgmmbpfsnqfc0ghmhgja',
    url='https://gitlab.gnome.org/api/v4/projects/World%2Fapostrophe/repository/archive.tar.gz?sha=refs%2Ftags%2Fv3.4',
    recursive=True,
    directory=True,
  ),
  build_system=meson_build_system,
  phases=meson_build_system.phases.replace('install', (_WRAP_INSTALL,)),
  inputs=(nix_apostrophe_deps,),
  impure_host_toolchain=True,
  synopsis='Distraction free Markdown editor for GNU/Linux',
  home_page='https://gitlab.gnome.org/World/apostrophe',
  license='GPL-3.0-or-later',
)
