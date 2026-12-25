# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines empty-file with runCommand: it creates an immutable 0-byte
# file with a fixed-output hash.  SODS outputs are directory trees, so create
# an empty output directory holding a single empty file instead of fetching a
# source.
_INSTALL = Shell(Text('mkdir -p "$out"\n: > "$out/empty-file"'))

nix_empty_file = package(
  name='empty-file',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='An immutable file in the store with a length of 0 bytes',
  home_page='https://github.com/NixOS/nixpkgs',
)
