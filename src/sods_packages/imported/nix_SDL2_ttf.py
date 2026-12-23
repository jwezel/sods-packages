# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_freetype import nix_freetype
from sods_packages.imported.nix_sdl2 import nix_sdl2

_SDL2_TTF_FLAGS = (
  Text('--disable-freetype-builtin'),
  Text('--disable-harfbuzz'),
  Text('--disable-sdltest'),
  Text('--disable-freetypetest'),
)

nix_SDL2_ttf = package(
  name='SDL2_ttf',
  version='2.24.0',
  source=origin(
    name='SDL2_ttf-2.24.0.tar.gz',
    sha256='1z9v8m7arnfihzb1xyk1w2pyv7cxyx1ld4mvr7dxp2jnnvkz2aqb',
    url='https://www.libsdl.org/projects/SDL_ttf/release/SDL2_ttf-2.24.0.tar.gz',
  ),
  build_system=gnu_build_system,
  configure_flags=_SDL2_TTF_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl2, nix_freetype),
  impure_host_toolchain=True,
  synopsis='Support for TrueType (.ttf) font files with Simple Directmedia Layer',
  home_page='https://github.com/libsdl-org/SDL_ttf',
  license='Zlib',
)
