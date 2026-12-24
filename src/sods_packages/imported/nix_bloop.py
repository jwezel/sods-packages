# Manual SODS package for the Nix triage target (prebuilt binary release).
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_zlib import nix_zlib

_INSTALL = Text('install -D -m 0755 "$src" "$out/bin/bloop"')

nix_bloop = package(
  name='bloop',
  version='2.1.4',
  source=origin(
    name='bloop-x86_64-pc-linux',
    sha256='09693sc2xjh87ihdwja9vk5hph3377ymr93b984v1gyaj1yd1swj',
    url='https://github.com/scalacenter/bloop/releases/download/v2.1.4/bloop-x86_64-pc-linux',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  needs_source_dir=False,
  inputs=(nix_zlib,),
  impure_host_toolchain=True,
  synopsis=(
    'Scala build server and command-line tool to make the compile and test '
    'developer workflows fast and productive in a build-tool-agnostic way'
  ),
  home_page='https://scalacenter.github.io/bloop/',
  license='Apache-2.0',
)
