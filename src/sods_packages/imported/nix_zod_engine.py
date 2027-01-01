# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_SDL_image import nix_SDL_image
from sods_packages.imported.nix_SDL_mixer import nix_SDL_mixer
from sods_packages.imported.nix_SDL_ttf import nix_SDL_ttf
from sods_packages.imported.nix_sdl12_compat import nix_sdl12_compat

# The 2011 sources need <ctime> for time() under modern gcc and build without
# MySQL support and without the wxWidgets launcher.  The Makefile assigns
# CFLAGS/LDFLAGS unconditionally, so override them on the make command line.
_BUILD = Text(
  r'''set -eu
(
  cd zod_src
  sed -i '1i#include <ctime>' common.cpp
  cflags="-c -g -std=gnu++98 $(sdl-config --cflags) -D DISABLE_OPENGL -D DISABLE_REGCHECK -D DISABLE_MYSQL"
  ldflags="$(sdl-config --libs) -lSDL_image -lSDL_mixer -lSDL_ttf -lm"
  make -j"${SODS_JOBS:-1}" CFLAGS="$cflags" LDFLAGS="$ldflags"
  make -j"${SODS_JOBS:-1}" CFLAGS="$cflags" LDFLAGS="$ldflags" map_editor
)'''
)

_INSTALL = Text(
  r'''set -eu
mkdir -p "$out/bin" "$out/libexec/zod-engine" "$out/share/zod-engine"
install -m755 zod_src/zod "$out/libexec/zod-engine/zod"
install -m755 zod_src/zod_map_editor "$out/libexec/zod-engine/zod_map_editor"
cp -a assets blank_maps ./*.map ./*.txt "$out/share/zod-engine/"
printf '#!/bin/sh\ncd "%s/share/zod-engine" || exit 1\nexec "%s/libexec/zod-engine/%s" "$@"\n' \
  "$out" "$out" zod > "$out/bin/zod"
printf '#!/bin/sh\ncd "%s/share/zod-engine" || exit 1\nexec "%s/libexec/zod-engine/%s" "$@"\n' \
  "$out" "$out" zod_map_editor > "$out/bin/zod_map_editor"
chmod 755 "$out/bin/zod" "$out/bin/zod_map_editor"'''
)

nix_zod_engine = package(
  name='zod-engine',
  version='2011-09-06',
  source=origin(
    name='zod-engine-2011-09-06',
    sha256='017v96aflrv07g8j8zk9mq8f8rqxl5228rjff5blq8dxpsv1sx7h',
    url='https://downloads.sourceforge.net/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
    urls=(
      'https://prdownloads.sourceforge.net/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
      'https://netcologne.dl.sourceforge.net/sourceforge/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
      'https://versaweb.dl.sourceforge.net/sourceforge/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
      'https://freefr.dl.sourceforge.net/sourceforge/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
      'https://osdn.dl.sourceforge.net/sourceforge/zod/linux_releases/zod_linux-2011-09-06.tar.gz',
    ),
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), Shell(_BUILD))),
    Phase('install', (Shell(_INSTALL),)),
  ),
  inputs=(
    nix_sdl12_compat,
    nix_SDL_image,
    nix_SDL_mixer,
    nix_SDL_ttf,
  ),
  impure_host_toolchain=True,
  synopsis='Multiplayer remake of ZED',
  home_page='https://zod.sourceforge.net/',
  license='GPL-3.0-or-later',
)
