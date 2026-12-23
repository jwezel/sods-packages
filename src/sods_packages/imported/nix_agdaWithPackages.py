# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Building Agda from Hackage requires a GHC/Cabal Haskell toolchain, which
# SODS does not provide as a package.  Upstream publishes a statically linked
# Linux release binary, so install that directly instead.
_INSTALL = Shell(
  Text(
    '''set -eu
mkdir -p "$out/bin"
tar -xJf "$src"
install -Dm755 agda "$out/bin/agda"'''
  )
)

nix_agdaWithPackages = package(
  name='agdaWithPackages',
  version='2.8.0.2',
  source=origin(
    name='Agda-v2.8.0.2-linux.tar.xz',
    sha256='1xyrzfi60kwfhxzi9g2i69mn3lb2g7bfahd8pdcyh6qvasxj9krb',
    url=(
      'https://github.com/agda/agda/releases/download/v2.8.0.2/'
      'Agda-v2.8.0.2-linux.tar.xz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='A dependently typed functional programming language and proof assistant',
  home_page='https://hackage.haskell.org/package/Agda',
  license='MIT',
)
