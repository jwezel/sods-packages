# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds flang from the LLVM monorepo against existing LLVM, Clang
# and MLIR libraries.  The official LLVM release archive ships a standalone
# flang driver linked against the host C++ runtime, so extract only the
# driver and its resource directory instead of rebuilding the whole monorepo.
_INSTALL = Text(
  'mkdir -p "$out/bin" "$out/lib"\n'
  'tar -xJf "$src" --strip-components=1 -C "$out" --wildcards \\\n'
  "  'LLVM-21.1.8-Linux-X64/bin/flang' \\\n"
  "  'LLVM-21.1.8-Linux-X64/bin/flang-21' \\\n"
  "  'LLVM-21.1.8-Linux-X64/bin/flang-new' \\\n"
  "  'LLVM-21.1.8-Linux-X64/lib/clang/21'\n"
)

nix_flang = package(
  name='flang',
  version='21.1.8',
  source=origin(
    name='LLVM-21.1.8-Linux-X64.tar.xz',
    sha256='sha256-s7fygB0V1Qc2rOo8c5gplNAlsBwvA1uRrjtJ0bV1cys=',
    url='https://github.com/llvm/llvm-project/releases/download/llvmorg-21.1.8/LLVM-21.1.8-Linux-X64.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='LLVM-based Fortran frontend',
  home_page='https://flang.llvm.org/',
  license='NCSA',
)
