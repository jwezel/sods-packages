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

nix_go_toolchain_alda = package(
  name='go-toolchain-alda',
  version='1.21.13',
  source=origin(
    name='go1.21.13.linux-amd64.tar.gz',
    sha256='502fc16d5910562461e6a6631fb6377de2322aad7304bf2bcd23500ba9dab4a7',
    url='https://go.dev/dl/go1.21.13.linux-amd64.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go toolchain for Alda',
  home_page='https://go.dev/',
  license='BSD-3-Clause',
)
