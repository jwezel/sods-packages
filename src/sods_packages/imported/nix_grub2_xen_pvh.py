# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bison, flex
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Nixpkgs' grub2_xen_pvh builds the grub2 package with xenPvhSupport = true,
# which configures --with-platform=xen_pvh --target=i386.  Use the upstream GNU
# release tarball so the generated configure script and po files are already
# present; the Xen PVH modules and grub-mkimage only need the parser generator,
# lexer, and Python helper scripts during the build.
nix_grub2_xen_pvh = package(
  name='grub2-xen-pvh',
  version='2.14',
  source=origin(
    name='grub-2.14.tar.gz',
    sha256='0rs9zzpq0b8mr6f0can03sl3637nwnk46dqp9q33g4kk7sxmyhfh',
    url='https://ftpmirror.gnu.org/grub/grub-2.14.tar.gz',
    urls=(
      'https://ftp.nluug.nl/pub/gnu/grub/grub-2.14.tar.gz',
      'https://mirrors.kernel.org/gnu/grub/grub-2.14.tar.gz',
      'https://ftp.gnu.org/pub/gnu/grub/grub-2.14.tar.gz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=(
    Text('--with-platform=xen_pvh'),
    Text('--target=i386'),
    Text('--disable-grub-mount'),
    Text('--disable-grub-mkfont'),
    Text('--disable-grub-themes'),
    Text('--disable-grub-emu-sdl'),
    Text('--disable-grub-emu-sdl2'),
    Text('--disable-liblzma'),
    Text('--disable-device-mapper'),
    Text('--disable-nls'),
    Text('--disable-werror'),
  ),
  inputs=(
    bison,
    flex,
    nix_python3_minimal,
  ),
  impure_host_toolchain=True,
  synopsis='GNU GRUB 2 Xen PVH platform build (grub-mkimage and i386-xen_pvh modules)',
  home_page='https://www.gnu.org/software/grub/',
  license='GPL-3.0-or-later',
)
