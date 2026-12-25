# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds this Laravel application with the PHP composer install hook and
# an npm frontend build.  SODS has no PHP or composer build system, so install
# the official release archive, which already contains the vendored PHP
# dependencies and compiled frontend assets.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar xf "$src" -C "$out"
chmod -R u+w "$out"'''
  )
)

nix_firefly_iii_data_importer = package(
  name='firefly-iii-data-importer',
  version='2.3.10',
  source=origin(
    name='DataImporter-v2.3.10.tar.gz',
    sha256='1waz06j5vga3yk7c7c1k8vamrids2ky8bhmmy5vrzlqy86yswyfa',
    url=(
      'https://github.com/firefly-iii/data-importer/releases/download/'
      'v2.3.10/DataImporter-v2.3.10.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Firefly III Data Importer can import data into Firefly III',
  home_page='https://github.com/firefly-iii/data-importer',
  license='AGPL-3.0-only',
)
