# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds haskell-language-server as a source-less wrapper around the
# Haskell package built against GHC 9.12.4, which needs a GHC/cabal toolchain
# and the full Hackage dependency graph.  Upstream publishes a self-contained
# Linux release archive with the wrapper and its prebuilt GHC 9.12.4 binaries
# and shared libraries, so install that release and expose the Nixpkgs wrapper
# names.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar xJf "$src" --strip-components=1 -C "$out" \
  haskell-language-server-2.15.0.0/bin/haskell-language-server-wrapper \
  haskell-language-server-2.15.0.0/bin/haskell-language-server-9.12.4 \
  haskell-language-server-2.15.0.0/lib/9.12.4 \
  haskell-language-server-2.15.0.0/scripts
ln -s haskell-language-server-9.12.4 \
  "$out/bin/haskell-language-server-9.12.4.20261102"
chmod -R u+w "$out"
'''
  )
)

nix_haskell_language_server = package(
  name='haskell-language-server',
  version='2.15.0.0',
  source=origin(
    name='haskell-language-server-2.15.0.0-x86_64-linux-ubuntu2404.tar.xz',
    sha256='0pdyirlapra0k4ddy7212lhvf76f5kfl8jfqdwj9kldmpysq790s',
    url=(
      'https://github.com/haskell/haskell-language-server/releases/download/'
      '2.15.0.0/'
      'haskell-language-server-2.15.0.0-x86_64-linux-ubuntu2404.tar.xz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='LSP server for GHC',
  home_page='https://hackage.haskell.org/package/haskell-language-server',
  license='Apache-2.0',
)
