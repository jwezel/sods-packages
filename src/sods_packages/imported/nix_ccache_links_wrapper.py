# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds ccacheWrapper from ccache.links, a source-less wrapper that
# links compiler names (cc, gcc, c++, g++) to the ccache binary.  Use the
# upstream static ccache binary release and create the same masquerade links
# instead of importing the runScript derivation or the source build's deep
# dependency graph.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin" "$out/share/doc/ccache"
cp ccache "$out/bin/ccache"
chmod 755 "$out/bin/ccache"
for name in cc c++ gcc g++ clang clang++; do
  ln -s ccache "$out/bin/$name"
done
for file in LICENSE.md MANUAL.md NEWS.md README.md ccache.1; do
  if [ -f "$file" ]; then
    cp "$file" "$out/share/doc/ccache/"
  fi
done'''
  )
)

nix_ccache_links_wrapper = package(
  name='ccache-links-wrapper',
  version='4.14.4',
  source=origin(
    name='ccache-4.14.4-linux-x86_64-musl-static.tar.xz',
    sha256='0nr8aa7zssxx202s25fi30hzjqpqnkd9dbyjwih8nc0jn766k3px',
    url='https://github.com/ccache/ccache/releases/download/v4.14.4/ccache-4.14.4-linux-x86_64-musl-static.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='System C compiler (wrapper script)',
  home_page='https://ccache.dev',
  license='GPL-3.0-or-later',
)
