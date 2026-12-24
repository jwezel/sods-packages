# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Arocc 0.0.0-dev requires Zig 0.16.0, while the imported Nixpkgs zig package
# is 0.15.2 and builds from source with CMake.  Upstream publishes a
# self-contained static Zig toolchain for linux-x86_64; unpack it as a build
# dependency.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar -xJf "$src" -C "$out" --strip-components=1
chmod -R u+w "$out"
mkdir -p "$out/bin"
ln -sf ../zig "$out/bin/zig"'''
  )
)

nix_zig_toolchain = package(
  name='zig-toolchain',
  version='0.16.0',
  source=origin(
    name='zig-x86_64-linux-0.16.0.tar.xz',
    sha256='70e49664a74374b48b51e6f3fdfbf437f6395d42509050588bd49abe52ba3d00',
    url='https://ziglang.org/download/0.16.0/zig-x86_64-linux-0.16.0.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='General-purpose programming language and toolchain',
  home_page='https://ziglang.org/',
  license='MIT',
)
