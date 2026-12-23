# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl12_compat import nix_sdl12_compat

_SDL_IMAGE_FLAGS = (
  Text('--disable-gif'),
  Text('--disable-jpg'),
  Text('--disable-png'),
  Text('--disable-tif'),
  Text('--disable-webp'),
  Text('--disable-xpm'),
  Text('--disable-xv'),
)

nix_SDL_image = package(
  name='SDL_image',
  version='1.2.12-unstable-2026-07-05',
  source=origin(
    name='source',
    sha256='198aclnpabjlrjp6n3qx0v55f41pc56fzibyb8mkfzwqf5pi4v3w',
    url=(
      'https://github.com/libsdl-org/SDL_image/archive/'
      '2ffb2e3e1eba037897164e3ac6c67570d8bccd79.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  configure_flags=_SDL_IMAGE_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl12_compat,),
  impure_host_toolchain=True,
  synopsis='SDL image library',
  home_page='https://github.com/libsdl-org/SDL_image',
  license='Zlib',
)
