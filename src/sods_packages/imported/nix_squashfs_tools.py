# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import which, xz, zlib, zstd
from sods.pkgs.buildsystems import (
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_MAKE_FLAGS = (
  'CONFIG=1 GZIP_SUPPORT=1 XZ_SUPPORT=1 ZSTD_SUPPORT=1 LZO_SUPPORT=0 '
  'LZ4_SUPPORT=0 XATTR_SUPPORT=1 XATTR_OS_SUPPORT=1 XATTR_DEFAULT=1 '
  'COMP_DEFAULT=gzip'
)

_BUILD = Text(
  f'make -C squashfs-tools -j"${{SODS_JOBS:-1}}" {_MAKE_FLAGS}'
)

_INSTALL = Text(
  'make -C squashfs-tools install INSTALL_DIR="$out/bin" '
  'INSTALL_MANPAGES_DIR="$out/share/man/man1" USE_PREBUILT_MANPAGES=y '
  f'{_MAKE_FLAGS}'
)

nix_squashfs_tools = package(
  name='squashfs-tools',
  version='4.7.5',
  source=origin(
    name='source',
    sha256='03s1vxxm86793gphw8svc1a2z8v714vl7bhwr4y0dsz2gfqvs3md',
    url='https://github.com/plougher/squashfs-tools/archive/4.7.5.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (Shell(GNU_ENVIRONMENT_SCRIPT), Shell(_BUILD))),
    Phase('install', (Shell(_INSTALL),)),
  ),
  inputs=(
    zlib,
    zstd,
    which,
    xz,
  ),
  impure_host_toolchain=True,
  synopsis='Tool for creating and unpacking squashfs filesystems',
  home_page='https://github.com/plougher/squashfs-tools',
  license='GPL-2.0-or-later',
)
