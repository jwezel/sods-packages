# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds dub-to-nix with runCommand and copies the helper script that
# lives in the Nixpkgs checkout.  Fetch the script directly from the pinned
# Nixpkgs revision, since it has no separate upstream release archive.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/build-support/dlang/dub-to-nix/dub-to-nix.py'
)

_INSTALL = Text('install -Dm755 "$src" "$out/bin/dub-to-nix"')

nix_dub_to_nix = package(
  name='dub-to-nix',
  version='27.05',
  source=origin(
    name='dub-to-nix.py',
    sha256='sha256-CEaOYKFEvDAWZCt1Fy7r1TjsrWbIVJs47kyQbZVA79k=',
    url=_NIXPKGS_RAW,
    executable=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Generate Nix definitions for DUB packages',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
