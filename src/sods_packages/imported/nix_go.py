# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds Go from source with a bootstrap toolchain.  The upstream
# project publishes official prebuilt Linux/amd64 toolchains for each release,
# which are the same version Nixpkgs packages.  Use that release instead of
# trying to build the compiler from source without a bootstrap Go.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar xzf "$src" -C "$out" --strip-components=1'''
  )
)

nix_go = package(
  name='go',
  version='1.27.4',
  source=origin(
    name='go1.27.4.linux-amd64.tar.gz',
    sha256='7226736c2339719cda28fbf3a54d71aa63bcefe376e98cef00034268dab24840',
    url='https://go.dev/dl/go1.27.4.linux-amd64.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go Programming language',
  home_page='https://go.dev/',
  license='BSD-3-Clause',
)
