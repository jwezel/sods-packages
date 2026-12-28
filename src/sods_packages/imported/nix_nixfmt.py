# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Upstream publishes the official formatter as a static release binary.  Use
# that binary instead of dragging the imported GHC/Haskell build chain into
# the dependency graph for the nixfmt-tree wrapper.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp "$src" "$out/bin/nixfmt"
chmod 755 "$out/bin/nixfmt"'''
  )
)

nix_nixfmt = package(
  name='nixfmt',
  version='1.5.0',
  source=origin(
    name='nixfmt',
    sha256='aa029247ab89c897e2f3948463967553f902f86e86e3402fa28cb29c4a44f745',
    url='https://github.com/NixOS/nixfmt/releases/download/v1.5.0/nixfmt',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Official formatter for Nix code',
  home_page='https://github.com/NixOS/nixfmt',
  license='MPL-2.0',
  needs_source_dir=False,
)
