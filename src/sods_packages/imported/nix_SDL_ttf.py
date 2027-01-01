# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bzip2
from sods.pkgs import zlib
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_brotli import nix_brotli
from sods_packages.imported.nix_freetype import nix_freetype
from sods_packages.imported.nix_libpng_apng import nix_libpng_apng
from sods_packages.imported.nix_sdl12_compat import nix_sdl12_compat

_SDL_TTF_FLAGS = (
  Text('--disable-sdltest'),
)

nix_SDL_ttf = package(
  name='SDL_ttf',
  version='2.0.11-unstable-2026-07-05',
  source=origin(
    name='source',
    sha256='1pzi3n79nnwhman7xrbn5mhb4hl0yp83zgim6alp4fjxhwnfrcrq',
    url=(
      'https://github.com/libsdl-org/SDL_ttf/archive/'
      '3af6dd26174bb719c241447d1ea55e40597bb9a6.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=_SDL_TTF_FLAGS,
  inputs=(
    nix_sdl12_compat,
    nix_freetype,
    zlib,
    nix_libpng_apng,
    nix_brotli,
    bzip2,
  ),
  impure_host_toolchain=True,
  synopsis='SDL TrueType library',
  home_page='https://github.com/libsdl-org/SDL_ttf',
  license='Zlib',
)
