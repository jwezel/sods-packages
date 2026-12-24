# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_zig_toolchain import nix_zig_toolchain

# Nixpkgs exposes the compiler as ``arocc`` with a cc-wrapper around it.  Build
# the actual compiler from the same upstream revision with Zig and expose it
# for the wrapper package.
_BUILD = Shell(
  Text(
    r'''set -eu
zig=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^zig-toolchain=//p' | head -n 1)
[ -n "$zig" ] || {
  echo 'arocc: zig-toolchain input is missing' >&2
  exit 1
}
export PATH="$zig/bin:$PATH"
export HOME="$PWD"
export ZIG_GLOBAL_CACHE_DIR="$PWD/.zig-global-cache"
mkdir -p "$ZIG_GLOBAL_CACHE_DIR"
TERM=dumb zig build install \
  -j"${SODS_JOBS:-1}" \
  --release=safe \
  -Dcpu=baseline \
  --prefix "$out"'''
  )
)

nix_arocc = package(
  name='arocc',
  version='0-unstable-2026-04-02',
  source=origin(
    name='source',
    sha256='sha256-f8Z0SXWx5Uia2TCMB5SUpcO8+xUnaWk32Oknva7xcxw=',
    url='https://github.com/Vexu/arocc/archive/5f5a050569a95ecc40a426f0c3666ae7ef987ede.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (_BUILD,)),
  ),
  inputs=(nix_zig_toolchain,),
  impure_host_toolchain=True,
  synopsis='C compiler written in Zig',
  home_page='http://aro.vexu.eu/',
  license='MIT OR Unicode-3.0',
)
