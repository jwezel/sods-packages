# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines elf-header with ``src = null``: it extracts ``elf/elf.h`` from
# the glibc source tarball referenced inside ``installPhase``.  Fetch the same
# upstream glibc release and perform the extraction directly.
_INSTALL = Text(
  r'''set -eu
mkdir -p "$out/include"
tar -xf "$src" glibc-2.44/elf/elf.h --to-stdout \
  | sed -e '/features\.h/d' \
  > "$out/include/elf.h"'''
)

nix_elf_header = package(
  name='elf-header',
  version='2.44',
  source=origin(
    name='glibc-2.44.tar.xz',
    sha256='0ry6ki14jvam8blmrincsrx0mr52n9l9a1a704qfiigkpvr01xip',
    url='https://ftpmirror.gnu.org/glibc/glibc-2.44.tar.xz',
    urls=(
      'https://ftp.nluug.nl/pub/gnu/glibc/glibc-2.44.tar.xz',
      'https://mirrors.kernel.org/gnu/glibc/glibc-2.44.tar.xz',
      'https://ftp.gnu.org/pub/gnu/glibc/glibc-2.44.tar.xz',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis="Datastructures of ELF according to the target platform's libc",
  home_page='https://www.gnu.org/software/libc/',
  license='LGPL-2.0-or-later',
)
