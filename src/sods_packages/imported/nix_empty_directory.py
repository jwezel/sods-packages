# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines empty-directory with runCommand: it creates an immutable
# empty directory with a fixed-output hash.  Recreate the empty output
# directory directly instead of fetching a source.
_INSTALL = Shell(Text('mkdir -p "$out"'))

nix_empty_directory = package(
  name='empty-directory',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='An immutable empty directory in the store',
  home_page='https://github.com/NixOS/nixpkgs',
)
