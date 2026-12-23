# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2 import nix_sdl2

nix_SDL2_gfx = package(
  name='SDL2_gfx',
  version='1.0.4',
  source=origin(
    name='SDL2_gfx-1.0.4.tar.gz',
    sha256='0qk2ax7f7grlxb13ba0ll3zlm8780s7j8fmrhlpxzjgdvldf1q33',
    url='http://www.ferzkopp.net/Software/SDL2_gfx/SDL2_gfx-1.0.4.tar.gz',
  ),
  build_system=gnu_build_system,
  outputs=('out', 'dev'),
  inputs=(nix_sdl2,),
  impure_host_toolchain=True,
  synopsis='SDL graphics drawing primitives and support functions',
  home_page='http://www.ferzkopp.net/wordpress/2016/01/02/sdl_gfx-sdl2_gfx/',
  license='Zlib',
)
