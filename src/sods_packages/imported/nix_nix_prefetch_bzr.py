# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_gnused import nix_gnused

# Nixpkgs' nix-prefetch-bzr is a shell script stored in the Nixpkgs tree and
# installed with makeWrapper (no upstream release tarball).  Fetch the script
# from the pinned Nixpkgs revision and wrap it with the bash and sed inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
gnused=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnused=//p' | head -n 1)
for value in "$bash" "$gnused"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-bzr: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/nix-prefetch-bzr"
chmod 755 "$out/libexec/nix-prefetch-bzr"
cat > "$out/bin/nix-prefetch-bzr" <<EOF
#!$bash/bin/sh
export PATH='$gnused/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/nix-prefetch-bzr' "\$@"
EOF
chmod 755 "$out/bin/nix-prefetch-bzr"'''
  )
)

nix_nix_prefetch_bzr = package(
  name='nix-prefetch-bzr',
  version='27.05',
  source=origin(
    name='nix-prefetch-bzr',
    sha256='15rprrpg1bh2k1bcwkp0lz3sn47rbz2nwa77pxaan3whgbwmnafg',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/build-support/fetchbzr/nix-prefetch-bzr'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, nix_gnused),
  impure_host_toolchain=True,
  synopsis='Script used to obtain source hashes for fetchbzr',
  home_page='',
  license='MIT',
)
