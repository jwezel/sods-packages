# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell

# Nixpkgs defines blas-ilp64 as the same source-less wrapper as blas, with the
# OpenBLAS provider overridden to build the 64-bit integer (ILP64) ABI.  Nix's
# openblas patch suppresses the _64 library/header suffix for ILP64 builds, so
# mirror that by disabling the suffix settings in cmake/system.cmake.
_BLAS_ILP64_FLAGS = (
  Text('-DTARGET=ATHLON'),
  Text('-DDYNAMIC_ARCH=ON'),
  Text('-DNO_AVX512=ON'),
  Text('-DUSE_OPENMP=OFF'),
  Text('-DNUM_THREADS=64'),
  Text('-DINTERFACE64=ON'),
  Text('-DNO_SUFFIX64=ON'),
  Text('-DBINARY=64'),
  Text('-DNOFORTRAN=ON'),
  Text('-DBUILD_WITHOUT_LAPACK=ON'),
  Text('-DBUILD_SHARED_LIBS=ON'),
  Text('-DBUILD_STATIC_LIBS=OFF'),
  Text('-DBUILD_TESTING=OFF'),
)

_NO_ILP64_SUFFIX = Shell(
  Text(
    r'''sed -i \
  -e '/^  set(SUFFIX64 64)$/d' \
  -e '/^  set(SUFFIX64_UNDERSCORE _64)$/d' \
  cmake/system.cmake'''
  )
)

_POST_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib" "$dev/include" "$dev/lib/pkgconfig"
cd "$out/lib"
lib=$(ls libopenblas.so.*.* 2>/dev/null | head -n 1)
if [ -z "$lib" ]; then
  echo "openblas shared library not found in $out/lib" >&2
  exit 1
fi
for name in libblas.so libblas.so.3 libcblas.so libcblas.so.3; do
  ln -sf "$lib" "$name"
done
if [ -d "$out/include" ]; then
  cp -a "$out/include/." "$dev/include/"
  rm -rf "$out/include"
fi
cat > "$dev/lib/pkgconfig/blas.pc" <<EOF
Name: blas
Version: 3
Description: BLAS FORTRAN implementation
Libs: -L$out/lib -lblas
Cflags: -I$dev/include
EOF
cat > "$dev/lib/pkgconfig/cblas.pc" <<EOF
Name: cblas
Version: 3
Description: BLAS C implementation
Cflags: -I$dev/include
Libs: -L$out/lib -lcblas
EOF'''
  )
)

nix_blas_ilp64 = package(
  name='blas-ilp64',
  version='3',
  source=origin(
    name='source',
    sha256='0xlzr8swwr5ggl83i8ccrixzvzj21r1w5y8h44yfrcw6mp8dy2hh',
    url='https://github.com/OpenMathLib/OpenBLAS/archive/v0.3.33.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  phases=cmake_build_system.phases.replace(
    'build', (Shell(Text('cmake --build build -j"${SODS_JOBS:-1}"')),)
  )
  .after('unpack', Phase('blas-ilp64-suffix', (_NO_ILP64_SUFFIX,)))
  .after('install', Phase('blas-aliases', (_POST_INSTALL,))),
  configure_flags=_BLAS_ILP64_FLAGS,
  outputs=('out', 'dev'),
  impure_host_toolchain=True,
  synopsis='openblas with just the BLAS C and FORTRAN ABI (ILP64)',
  home_page='https://github.com/OpenMathLib/OpenBLAS',
  license='BSD-3-Clause',
)
