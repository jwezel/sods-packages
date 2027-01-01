# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openblas import nix_openblas
from sods_packages.imported.nix_patchelf import nix_patchelf

# Nixpkgs implements ``lapack`` as a wrapper derivation around the configured
# LAPACK provider (OpenBLAS here): it copies the provider's liblapack and
# liblapacke shared libraries, stamps their soname/rpath, and installs the
# LAPACK headers and pkg-config files.  There is no upstream source to fetch.
_INSTALL = Shell(
  Text(
    r'''set -eu
input() {
  printf '%s\n' "${SODS_INPUTS:-}" | sed -n "s/^$1=//p" | head -n 1
}
openblas=$(input openblas)
patchelf=$(input patchelf)/bin/patchelf
if [ -z "$openblas" ]; then
  echo 'lapack: missing provider input' >&2
  exit 1
fi
version=3
canonical=".so.$version"
mkdir -p "$out/lib" "$dev/include" "$dev/lib/pkgconfig"

if [ -e "$openblas/lib/liblapack.so.$version" ]; then
  liblapack="$openblas/lib/liblapack.so.$version"
else
  liblapack="$openblas/lib/libopenblas.so.0"
fi
if [ ! -e "$liblapack" ]; then
  echo "lapack: $liblapack does not exist" >&2
  exit 1
fi
cp -L "$liblapack" "$out/lib/liblapack$canonical"
chmod +w "$out/lib/liblapack$canonical"
"$patchelf" --set-soname "liblapack$canonical" "$out/lib/liblapack$canonical"
"$patchelf" --set-rpath "$("$patchelf" --print-rpath "$out/lib/liblapack$canonical"):$openblas/lib" "$out/lib/liblapack$canonical"
ln -s "liblapack$canonical" "$out/lib/liblapack.so"

headers="$openblas/include"
if [ ! -f "$headers/lapack.h" ]; then
  echo 'lapack: lapack.h not found in openblas' >&2
  exit 1
fi
install -D "$headers/lapack.h" "$dev/include/lapack.h"
for header in "$headers"/lapacke*.h; do
  [ -e "$header" ] || continue
  install -D "$header" "$dev/include/$(basename "$header")"
done

cat <<EOF > "$dev/lib/pkgconfig/lapack.pc"
Name: lapack
Version: $version
Description: LAPACK FORTRAN implementation
Cflags: -I$dev/include
Libs: -L$out/lib -llapack
EOF

if [ -e "$openblas/lib/liblapacke.so.$version" ]; then
  liblapacke="$openblas/lib/liblapacke.so.$version"
else
  liblapacke="$openblas/lib/libopenblas.so.0"
fi
if [ ! -e "$liblapacke" ]; then
  echo "lapack: $liblapacke does not exist" >&2
  exit 1
fi
cp -L "$liblapacke" "$out/lib/liblapacke$canonical"
chmod +w "$out/lib/liblapacke$canonical"
"$patchelf" --set-soname "liblapacke$canonical" "$out/lib/liblapacke$canonical"
"$patchelf" --set-rpath "$("$patchelf" --print-rpath "$out/lib/liblapacke$canonical"):$openblas/lib" "$out/lib/liblapacke$canonical"
if [ -f "$out/lib/liblapacke.so.$version" ]; then
  ln -s "liblapacke.so.$version" "$out/lib/liblapacke.so"
fi

cat <<EOF > "$dev/lib/pkgconfig/lapacke.pc"
Name: lapacke
Version: $version
Description: LAPACK C implementation
Cflags: -I$dev/include
Libs: -L$out/lib -llapacke
EOF'''
  )
)

nix_lapack = package(
  name='lapack',
  version='3',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  outputs=('out', 'dev'),
  inputs=(
    nix_openblas,
    nix_patchelf,
  ),
  impure_host_toolchain=True,
  synopsis='openblas with just the LAPACK C and FORTRAN ABI',
  home_page='https://github.com/OpenMathLib/OpenBLAS',
  license='BSD-3-Clause',
)
