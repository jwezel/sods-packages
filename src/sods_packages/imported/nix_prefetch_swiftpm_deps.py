# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds prefetch-swiftpm-deps with writeShellApplication around the
# script shipped in the Nixpkgs checkout, so it has no separate upstream
# source archive.  Fetch the script directly from the pinned Nixpkgs revision
# and install it with an explicit bash shebang.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/development/compilers/swift/by-name/pr/'
  'prefetch-swiftpm-deps/prefetch-swiftpm-deps.sh'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
install -Dm644 "$src" "$out/bin/prefetch-swiftpm-deps"
sed -i '1i #!/usr/bin/env bash' "$out/bin/prefetch-swiftpm-deps"
chmod 755 "$out/bin/prefetch-swiftpm-deps"'''
  )
)

nix_prefetch_swiftpm_deps = package(
  name='prefetch-swiftpm-deps',
  version='0',
  source=origin(
    name='prefetch-swiftpm-deps.sh',
    sha256='sha256-P1URXgPQk6Vpk0P09V0v8c0vWt9nKpm2d6fF8nzmWpI=',
    url=_NIXPKGS_RAW,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Prefetch SwiftPM dependencies for use by fetchSwiftPMDeps',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
