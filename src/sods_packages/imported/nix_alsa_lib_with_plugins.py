# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_alsa_lib import nix_alsa_lib

# Nixpkgs defines alsa-lib-with-plugins as a runCommand wrapper that merges
# alsa-lib's outputs with alsa-plugins' lib/alsa-lib plugin modules.  The
# imported alsa-plugins package pulls in ffmpeg and a 580-package dependency
# closure, so build alsa-plugins with the optional external-codec plugins
# disabled; the builtin mix, oss, usbstream and arcamav plugins remain.
_ALSA_PLUGINS_FLAGS = (
  Text('--disable-jack'),
  Text('--disable-pulseaudio'),
  Text('--disable-samplerate'),
  Text('--disable-libav'),
  Text('--disable-a52'),
  Text('--disable-lavrate'),
  Text('--disable-speexdsp'),
  Text('--disable-aaf'),
  Text('--disable-maemo-plugin'),
)

_alsa_plugins_core = package(
  name='alsa-plugins-core',
  version='1.2.12',
  source=origin(
    name='alsa-plugins-1.2.12.tar.bz2',
    sha256='1wk6kgrnmp6vkjap3qijvyl4a0pgn3fdi5aqla32v3jf60ysin3v',
    url='https://www.alsa-project.org/files/pub/plugins/alsa-plugins-1.2.12.tar.bz2',
    urls=(
      'http://alsa.cybermirror.org/plugins/alsa-plugins-1.2.12.tar.bz2',
      'http://www.mirrorservice.org/sites/ftp.alsa-project.org/pub/plugins/alsa-plugins-1.2.12.tar.bz2',
    ),
  ),
  build_system=gnu_build_system,
  configure_flags=_ALSA_PLUGINS_FLAGS,
  inputs=(nix_alsa_lib,),
  impure_host_toolchain=True,
  synopsis='Various plugins for ALSA',
  home_page='https://alsa-project.org/',
  license='LGPL-2.1-or-later OR LGPL-2.0-or-later OR GPL-2.0-or-later',
)

_INSTALL = Shell(
  Text(
    r'''set -eu
alsa=
plugins=
while IFS='=' read -r name path; do
  case "$name" in
    alsa-lib) alsa=$path ;;
    alsa-plugins-core) plugins=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$alsa" ] || [ -z "$plugins" ]; then
  echo 'alsa-lib-with-plugins: missing alsa-lib or alsa-plugins-core input' >&2
  exit 1
fi
mkdir -p "$out"
cp -a "$alsa/." "$out/"
chmod -R u+w "$out"
if [ -d "$plugins/lib/alsa-lib" ]; then
  mkdir -p "$out/lib/alsa-lib"
  cp -a "$plugins/lib/alsa-lib/." "$out/lib/alsa-lib/"
fi'''
  )
)

nix_alsa_lib_with_plugins = package(
  name='alsa-lib-with-plugins',
  version='1.2.16.1',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_alsa_lib, _alsa_plugins_core),
  impure_host_toolchain=True,
  synopsis='Wrapper to ease access to ALSA plugins',
  home_page='',
  license='',
)
