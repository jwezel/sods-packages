# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_gfortran import nix_gfortran
from sods_packages.imported.nix_gmp_with_cxx import nix_gmp_with_cxx
from sods_packages.imported.nix_gettext import nix_gettext
from sods_packages.imported.nix_isl import nix_isl
from sods_packages.imported.nix_libmpc import nix_libmpc
from sods_packages.imported.nix_libxcrypt import nix_libxcrypt
from sods_packages.imported.nix_mpfr import nix_mpfr
from sods.pkgs import zlib

# Build OpenBLAS with its own Makefile instead of CMake: the CMake package in
# Nixpkgs drags in curl, libarchive, python3 and a large documentation stack
# that the OpenBLAS build does not need.
_INSTALL = Shell(Text('make install PREFIX="$out"'))

nix_openblas = package(
  name='openblas',
  version='0.3.33',
  source=origin(
    name='source',
    sha256='0xlzr8swwr5ggl83i8ccrixzvzj21r1w5y8h44yfrcw6mp8dy2hh',
    url='https://github.com/OpenMathLib/OpenBLAS/archive/v0.3.33.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check').replace('install', (_INSTALL,)),
  inputs=(
    nix_gfortran,
    nix_mpfr,
    nix_gmp_with_cxx,
    nix_libmpc,
    nix_isl,
    nix_libxcrypt,
    nix_gettext,
    zlib,
  ),
  impure_host_toolchain=True,
  synopsis='Basic Linear Algebra Subprograms',
  home_page='https://github.com/OpenMathLib/OpenBLAS',
  license='BSD-3-Clause',
)
