# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2 import nix_sdl2

_SDL12_COMPAT_FLAGS = (
  Text('-DSDL12TESTS=OFF'),
  Text('-DSTATICDEVEL=OFF'),
)

nix_sdl12_compat = package(
  name='sdl12-compat',
  version='1.2.78',
  source=origin(
    name='source',
    sha256='1fkh4rqp0rd8zc1agr701skgnlkm7713s3g859w3iwv5q36xkbmy',
    url='https://github.com/libsdl-org/sdl12-compat/archive/release-1.2.78.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_SDL12_COMPAT_FLAGS,
  inputs=(nix_sdl2,),
  impure_host_toolchain=True,
  synopsis='Cross-platform multimedia library - build SDL 1.2 applications against 2.0',
  home_page='https://www.libsdl.org/',
  license='Zlib',
)
