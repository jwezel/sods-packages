# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_go_toolchain_hover import nix_go_toolchain_hover

# Nixpkgs builds kubo-fs-repo-migrations as a symlinkJoin over sixteen
# buildGoModule derivations, each fetched from its own release tag.  The
# release tags for every active migration match the current upstream tree, so
# build them from one pinned checkout.  fs-repo-10-to-11 and fs-repo-11-to-12
# are broken with modern Go and are replaced by stubs upstream; do the same.
_MIGRATIONS = (
  'fs-repo-0-to-1',
  'fs-repo-1-to-2',
  'fs-repo-2-to-3',
  'fs-repo-3-to-4',
  'fs-repo-4-to-5',
  'fs-repo-5-to-6',
  'fs-repo-6-to-7',
  'fs-repo-7-to-8',
  'fs-repo-8-to-9',
  'fs-repo-9-to-10',
  'fs-repo-12-to-13',
  'fs-repo-13-to-14',
  'fs-repo-14-to-15',
  'fs-repo-15-to-16',
)

_STUBS = (
  'fs-repo-10-to-11',
  'fs-repo-11-to-12',
)

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-hover)
export GOROOT="$GO"
export PATH="$GO/bin:$PATH"
export GOTOOLCHAIN=local
export GO111MODULE=on
export GOFLAGS=-mod=vendor
export CGO_ENABLED=0
export GOPROXY=off
export GOPATH="$PWD/.gopath"
export GOMODCACHE="$PWD/.gomodcache"
export GOCACHE="$PWD/.gocache"
export HOME="$PWD"
BIN="$PWD/_bin"
mkdir -p "$BIN"
for d in ''' + ' '.join(_MIGRATIONS) + r'''; do
  (cd "$d" && go build -buildvcs=false -o "$BIN/$d" .)
done'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp _bin/* "$out/bin/"
chmod 755 "$out/bin"/*
for pname in ''' + ' '.join(_STUBS) + r'''; do
  cat > "$out/bin/$pname" <<EOF
#!/bin/sh
echo '$pname is broken with the latest Go version.'
echo 'The purpose of this stub is to prevent the fs-repo-migrations program from downloading unsigned binaries from the internet.'
EOF
  chmod 755 "$out/bin/$pname"
done'''
  )
)

nix_kubo_fs_repo_migrations = package(
  name='kubo-fs-repo-migrations',
  version='16.1.0.1',
  source=origin(
    name='source',
    sha256='19vjg23xxjp0razfm5qfn0rjrnigaypda3xjp8mxbfd88k5iy552',
    url='https://codeload.github.com/ipfs/fs-repo-migrations/tar.gz/0907f65847701cd9109a4d26b31933b4af5114ea',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('build', (_BUILD,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_go_toolchain_hover,
  ),
  impure_host_toolchain=True,
  synopsis='Several individual migrations for migrating the filesystem repository of Kubo one version at a time',
  home_page='https://github.com/ipfs/fs-repo-migrations',
  license='MIT',
)
