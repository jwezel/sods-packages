# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_zlib import nix_zlib

_LIBPNG_FLAGS = (
  Text('-DPNG_SHARED=ON'),
  Text('-DPNG_STATIC=OFF'),
  Text('-DPNG_TESTS=OFF'),
  Text('-DPNG_TOOLS=OFF'),
  Text('-DPNG_FRAMEWORK=OFF'),
)

nix_libpng = package(
  name='libpng',
  version='1.6.59',
  source=origin(
    name='libpng-1.6.59.tar.xz',
    sha256='12a3vczm54yz1cwai027clxxqkg7sr5v3ivakg5h7y1piaix43fq',
    url='https://download.sourceforge.net/libpng/libpng-1.6.59.tar.xz',
  ),
  build_system=cmake_build_system,
  configure_flags=_LIBPNG_FLAGS,
  inputs=(nix_zlib,),
  impure_host_toolchain=True,
  synopsis='Official PNG reference library',
  home_page='https://www.libpng.org/pub/png/libpng.html',
  license='libpng-2.0',
)
