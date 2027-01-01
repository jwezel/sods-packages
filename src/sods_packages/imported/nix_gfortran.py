# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bison, flex, which, zlib
from sods.pkgs.buildsystems import GNU_ENVIRONMENT_SCRIPT, gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_texinfo import nix_texinfo
from sods_packages.imported.nix_isl import nix_isl
from sods_packages.imported.nix_libmpc import nix_libmpc
from sods_packages.imported.nix_gettext import nix_gettext
from sods_packages.imported.nix_perl import nix_perl
from sods_packages.imported.nix_mpfr import nix_mpfr
from sods_packages.imported.nix_gmp_with_cxx import nix_gmp_with_cxx
from sods_packages.imported.nix_autoconf_2_69 import nix_autoconf_2_69
from sods_packages.imported.nix_libxcrypt import nix_libxcrypt

# GCC does not allow in-tree builds and ships its own zlib copy, so configure
# from ../build against the unpacked source tree.
_CONFIGURE = Shell(
  Text('''if [ -d zlib ]; then rm -rf zlib; fi
mkdir -p ../build
cd ../build
set --
while IFS= read -r flag; do
  if [ -n "$flag" ]; then set -- "$@" "$flag"; fi
done <<EOF
$SODS_CONFIGURE_FLAGS
EOF
../source/configure --prefix="$out" "$@"''')
)

nix_gfortran = package(
  name='gfortran',
  version='16.2.0',
  source=origin(
    name='gcc-16.2.0.tar.xz',
    sha256='0gjw120wr4l1gvn2gz4x0x2w1zbzyc00da8sfdq34wvzb4lqwwz6',
    url='https://mirrorservice.org/sites/sourceware.org/pub/gcc/releases/gcc-16.2.0/gcc-16.2.0.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check').replace(
    'configure', (Shell(GNU_ENVIRONMENT_SCRIPT), _CONFIGURE)
  ),
  configure_flags=(
    Text('--enable-languages=fortran'),
    Text('--disable-bootstrap'),
    Text('--disable-multilib'),
    Text('--disable-nls'),
    Text('--enable-host-shared'),
    Text('--disable-libstdcxx-pch'),
    Text('--without-included-gettext'),
    Text('--with-system-zlib'),
    Text('--enable-static'),
    Text('--disable-libcc1'),
    Text('--enable-default-pie'),
    Text('--enable-threads=posix'),
    Text('--enable-__cxa_atexit'),
  ),
  outputs=('out', 'man', 'info', 'lib', 'libgcc'),
  inputs=(
    nix_texinfo,
    nix_isl,
    nix_libmpc,
    zlib,
    nix_gettext,
    nix_perl,
    nix_mpfr,
    which,
    bison,
    flex,
    nix_gmp_with_cxx,
    nix_autoconf_2_69,
    nix_libxcrypt,
  ),
  impure_host_toolchain=True,
  synopsis='GNU Compiler Collection, version 16.2.0',
  home_page='https://gcc.gnu.org/',
  license='GPL-3.0-or-later',
)
