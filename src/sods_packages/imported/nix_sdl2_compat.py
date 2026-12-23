# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl3 import nix_sdl3

_SDL2_COMPAT_FLAGS = (
  Text('-DSDL2COMPAT_TESTS=OFF'),
  Text('-DSDL2COMPAT_X11=OFF'),
)

nix_sdl2_compat = package(
  name='sdl2-compat',
  version='2.32.74',
  source=origin(
    name='source',
    sha256='1cmqc1a255bfavd0pdggn6b2m0msnv3dq21b7cvi0abm940kbzz8',
    url=(
      'https://github.com/libsdl-org/sdl2-compat/archive/refs/tags/'
      'release-2.32.74.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_SDL2_COMPAT_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl3,),
  impure_host_toolchain=True,
  synopsis='SDL2 compatibility layer that uses SDL3 behind the scenes',
  home_page='https://libsdl.org',
  license='Zlib',
)
