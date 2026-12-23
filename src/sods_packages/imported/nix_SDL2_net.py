# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2 import nix_sdl2

nix_SDL2_net = package(
  name='SDL2_net',
  version='2.4.0',
  source=origin(
    name='source',
    sha256='1v1jaz3gdxm87r3hi5zpldmrx2ry91pw1d5jvfwy1ap82gjm6chl',
    url='https://github.com/libsdl-org/SDL_net/archive/release-2.4.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=(Text('--disable-examples'),),
  outputs=('out', 'dev'),
  inputs=(nix_sdl2,),
  impure_host_toolchain=True,
  synopsis='SDL multiplatform networking library',
  home_page='https://github.com/libsdl-org/SDL_net',
  license='Zlib',
)
