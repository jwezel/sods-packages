# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
unzip -qo "$src" -d "$out"
chmod -R u+w "$out"'''
  )
)

nix_cosmocc = package(
  name='cosmocc',
  version='4.0.2',
  source=origin(
    name='cosmocc-3.9.2.zip',
    sha256='14q1hlp77ky9m0l6cwlp90mggdvgk5sl5l6gy7rhklzwcnpi7zzl',
    url='https://github.com/jart/cosmopolitan/releases/download/3.9.2/cosmocc-3.9.2.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_unzip,),
  impure_host_toolchain=True,
  synopsis='Compilers for Cosmopolitan C/C++ programs',
  home_page='https://justine.lol/cosmopolitan/',
  license='ISC',
)
