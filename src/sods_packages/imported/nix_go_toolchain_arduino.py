# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar xzf "$src" -C "$out" --strip-components=1'''
  )
)

nix_go_toolchain_arduino = package(
  name='go-toolchain-arduino',
  version='1.27.3',
  source=origin(
    name='go1.27.3.linux-amd64.tar.gz',
    sha256='65efbc80fdc1fa2cd2631cad5b481777a68e8725f34e89f50fc6ac714e379b40',
    url='https://go.dev/dl/go1.27.3.linux-amd64.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go toolchain for Arduino CLI',
  home_page='https://go.dev/',
  license='BSD-3-Clause',
)
