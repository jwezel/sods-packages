# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines libretroPackages as a source-less dummy stdenvNoCC derivation
# whose only purpose is to pass nixpkgs-vet validation for the libretro package
# set.  Its install phase creates an empty $out directory; recreate that
# directly instead of fetching a source.
_INSTALL = Shell(Text('set -eu\nmkdir -p "$out"'))

nix_libretroPackages = package(
  name='libretroPackages',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Dummy package for the libretro package set',
)
