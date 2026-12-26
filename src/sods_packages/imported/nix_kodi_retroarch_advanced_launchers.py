# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines kodi-retroarch-advanced-launchers with a source-less
# stdenv.mkDerivation whose buildCommand creates launcher scripts from an
# optional `cores` list (empty by default).  Recreate the default output,
# an empty $out/bin directory, instead of fetching a source.
_INSTALL = Shell(Text('set -eu\nmkdir -p "$out/bin"'))

nix_kodi_retroarch_advanced_launchers = package(
  name='kodi-retroarch-advanced-launchers',
  version='0.2',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Kodi retroarch advanced launchers',
  license='GPL-3.0',
)
