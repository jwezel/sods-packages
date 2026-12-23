# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2_compat import nix_sdl2_compat

_SDL2_SOUND_FLAGS = (
  Text('-DSDLSOUND_BUILD_DOCS=OFF'),
  Text('-DSDLSOUND_BUILD_STATIC=OFF'),
  Text('-DSDLSOUND_BUILD_TEST=OFF'),
)

nix_SDL2_sound = package(
  name='SDL2_sound',
  version='2.0.6',
  source=origin(
    name='source',
    sha256='0s4mjsc12b2ahj0wll91cqy34ac6z7jr3x0nqm02nf57ks1blsj3',
    url='https://github.com/icculus/SDL_sound/archive/v2.0.6.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_SDL2_SOUND_FLAGS,
  inputs=(nix_sdl2_compat,),
  impure_host_toolchain=True,
  synopsis='SDL2 sound library',
  home_page='https://www.icculus.org/SDL_sound/',
  license='Zlib OR  OR Artistic-1.0 OR LGPL-2.1-only',
)
