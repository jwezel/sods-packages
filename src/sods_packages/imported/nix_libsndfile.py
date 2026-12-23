# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_LIBSNDFILE_FLAGS = (
  Text('-DBUILD_SHARED_LIBS=ON'),
  Text('-DBUILD_PROGRAMS=OFF'),
  Text('-DBUILD_EXAMPLES=OFF'),
  Text('-DBUILD_TESTING=OFF'),
  Text('-DENABLE_CPACK=OFF'),
  Text('-DENABLE_EXTERNAL_LIBS=OFF'),
  Text('-DENABLE_MPEG=OFF'),
)

nix_libsndfile = package(
  name='libsndfile',
  version='1.2.2',
  source=origin(
    name='source',
    sha256='0hijdx2cflxvalwq28mskxbb6j0kxzxz9mh3d668fshlxpy9gqrh',
    url='https://github.com/libsndfile/libsndfile/archive/1.2.2.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_LIBSNDFILE_FLAGS,
  impure_host_toolchain=True,
  synopsis='C library for reading and writing files containing sampled sound',
  home_page='https://libsndfile.github.io/libsndfile/',
  license='LGPL-2.0-or-later',
)
