# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_alsa_lib_with_plugins import _alsa_plugins_core

# Nixpkgs defines alsa-plugins-wrapper as a generated shell script (named
# ``ap64``) that sets ALSA_PLUGIN_DIRS to alsa-plugins' lib/alsa-lib and runs
# its arguments.  The full imported alsa-plugins package pulls in ffmpeg and a
# 580-package closure, so point at the reduced alsa-plugins-core build already
# used by alsa-lib-with-plugins.
_INSTALL = Shell(
  Text(
    r'''set -eu
plugins=
while IFS='=' read -r name path; do
  case "$name" in
    alsa-plugins-core) plugins=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$plugins" ]; then
  echo 'alsa-plugins-wrapper: missing alsa-plugins-core input' >&2
  exit 1
fi
mkdir -p "$out/bin"
{
  printf '#!/bin/sh\n'
  printf 'ALSA_PLUGIN_DIRS="%s/lib/alsa-lib" exec "$@"\n' "$plugins"
} > "$out/bin/ap64"
chmod 755 "$out/bin/ap64"'''
  )
)

nix_alsa_plugins_wrapper = package(
  name='alsa-plugins-wrapper',
  version='1.2.12',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(_alsa_plugins_core,),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='',
)
