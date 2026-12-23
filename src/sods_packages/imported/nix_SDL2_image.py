# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2 import nix_sdl2

_SDL2_IMAGE_FLAGS = (
  Text('--disable-tests'),
  Text('--disable-avif'),
  Text('--disable-jxl'),
  Text('--disable-tif'),
  Text('--disable-webp'),
)

nix_SDL2_image = package(
  name='SDL2_image',
  version='2.8.12',
  source=origin(
    name='SDL2_image-2.8.12.tar.gz',
    sha256='10akg3wzkpgs07kwbrk9z71x6rlrrilzpbzllhyc2vjka3xmwgrr',
    url='https://www.libsdl.org/projects/SDL_image/release/SDL2_image-2.8.12.tar.gz',
  ),
  build_system=gnu_build_system,
  configure_flags=_SDL2_IMAGE_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl2,),
  impure_host_toolchain=True,
  synopsis='SDL image library',
  home_page='https://github.com/libsdl-org/SDL_image',
  license='Zlib',
)
