# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bzip2
from sods.pkgs import which
from sods.pkgs import xz
from sods.pkgs import zlib
from sods.pkgs import zstd
from sods.pkgs.buildsystems import (
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_icu4c import nix_icu4c
from sods_packages.imported.nix_libxcrypt import nix_libxcrypt
from sods_packages.imported.nix_python3 import nix_python3

# Nixpkgs bootstraps Boost with bootstrap.sh and builds with b2 instead of
# the generic GNU configure/make phases.
_BOOTSTRAP = Shell(
  Text(
    r'''set -eu
icu=
while IFS='=' read -r name path; do
  case "$name" in
    icu4c|icu4c-*) icu=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
# Boost 1.91's b2 engine provides the kernel modules built in; bootstrap the
# engine from the boost source itself.
./bootstrap.sh --prefix="$out" --includedir="$dev/include" \
  --libdir="$out/lib" --with-toolset=gcc --with-icu="$icu"'''
  )
)

_B2_ARGS = (
  '--includedir="$dev/include" --libdir="$out/lib"',
  '-j"${SODS_JOBS:-1}" --layout=system variant=release threading=multi',
  'link=shared',
  'define=BOOST_STACKTRACE_LIBCXX_RUNTIME_MAY_CAUSE_MEMORY_LEAK',
  'runtime-link=shared debug-symbols=off toolset=gcc --without-python',
)

_BUILD = Shell(Text('set -eu\n./b2 ' + ' '.join(_B2_ARGS)))

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$dev/share/boostbook"
cp -a tools/boostbook/xsl tools/boostbook/dtd "$dev/share/boostbook/"
'''
    + './b2 '
    + ' '.join(_B2_ARGS)
    + ' install'
  )
)

nix_boost = package(
  name='boost',
  version='1.91.0',
  source=origin(
    name='boost_1_91_0.tar.bz2',
    sha256='1xb42bsxaicvrnqcvlim0x6fla4hppz3f1d9vxmmqf8k9476npny',
    url='https://archives.boost.io/release/1.91.0/source/boost_1_91_0.tar.bz2',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('configure', (Shell(GNU_ENVIRONMENT_SCRIPT), _BOOTSTRAP)),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), _BUILD)),
    Phase('install', (_INSTALL,)),
  ),
  outputs=('out', 'dev'),
  inputs=(
    bzip2,
    zlib,
    nix_icu4c,
    zstd,
    which,
    xz,
    nix_libxcrypt,
    nix_python3,
  ),
  impure_host_toolchain=True,
  synopsis='Collection of C++ libraries',
  home_page='http://boost.org/',
  license='BSL-1.0',
)
