'''libredirect, converted from the Nixpkgs recipe.

The Nixpkgs recipe carries its source inline as ``libredirect.c`` in the
Nixpkgs tree, so the source is fetched from the pinned revision directly.
'''
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_build = Shell(
  Text(
    '${CC:-cc} -Wall -std=c99 -O3 -fPIC "$src" -shared -o libredirect.so'
  )
)

_install = Shell(
  Text(
    'mkdir -p "$out/lib" "$hook/nix-support"\n'
    'install -D -m755 libredirect.so "$out/lib/libredirect.so"\n'
    'cat > "$hook/nix-support/setup-hook" <<EOF\n'
    'echo "Setting up libredirect"\n'
    'export LD_PRELOAD="$out/lib/libredirect.so"\n'
    'EOF'
  )
)

nix_libredirect = package(
  name='libredirect',
  version='0',
  source=origin(
    name='libredirect.c',
    sha256='107qr0vib90fiq92h6mh4ykx5gr87gg7jqiabdxzwbbqikbxbq62',
    url='https://raw.githubusercontent.com/NixOS/nixpkgs/23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/pkgs/by-name/li/libredirect/libredirect.c',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('build', (_build,)),
    Phase('install', (_install,)),
  ),
  outputs=('out', 'hook'),
  impure_host_toolchain=True,
  synopsis='LD_PRELOAD library to intercept and rewrite the paths in glibc calls',
  license='MIT',
)
