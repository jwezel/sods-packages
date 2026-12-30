# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_go_toolchain_treefmt import nix_go_toolchain_treefmt

_UNPACK = Shell(
  UNPACK_SCRIPT
  + Text(
    r'''
set -eu
tarsum_go=$(printf '%s\n' "$SODS_SOURCES" | sed -n 's/^tarsum.go=//p' | head -n 1)
if [ -z "$tarsum_go" ]; then
  echo 'tarsum: missing tarsum.go source' >&2
  exit 1
fi
mkdir tarsum
cp "$tarsum_go" tarsum/tarsum.go'''
  )
)

_BUILD = Shell(
  Text(
    r'''set -eu
GO=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^go-toolchain-treefmt=//p' | head -n 1)
if [ -z "$GO" ]; then
  echo 'tarsum: missing go-toolchain-treefmt input' >&2
  exit 1
fi
moby="$PWD"
cd tarsum
export GOROOT="$GO"
export PATH="$GO/bin:$PATH"
export GOPATH="$PWD"
export GOCACHE="$PWD/.go-cache"
export GOTOOLCHAIN=local
export GO111MODULE=off
export CGO_ENABLED=0
export GOFLAGS=-trimpath
mkdir -p src/github.com/docker/docker/daemon/builder/remotecontext
ln -sT "$moby/daemon/builder/remotecontext/internal/tarsum" \
  src/github.com/docker/docker/daemon/builder/remotecontext/tarsum
go build'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
bin=tarsum
if [ -d tarsum ]; then
  bin=tarsum/tarsum
fi
mkdir -p "$out/bin"
cp "$bin" "$out/bin/tarsum"
chmod 755 "$out/bin/tarsum"'''
  )
)

nix_tarsum = package(
  name='tarsum',
  version='29.10.1',
  source=origin(
    name='moby-docker-v29.10.1',
    sha256='sha256-Eww36dviOrGxWTY4t66eEvGc4bONzr3Y/o22lKI6yhU=',
    url='https://github.com/moby/moby/archive/refs/tags/docker-v29.10.1.tar.gz',
    recursive=True,
    directory=True,
  ),
  sources=(
    origin(
      name='tarsum.go',
      sha256='08m3s0dzbda83d3z9hlgj1y3mlbsjhv37qqk6pzhlhv9k0s1f8cx',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/docker/tarsum.go'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('build', (_BUILD,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_go_toolchain_treefmt,
  ),
  impure_host_toolchain=True,
  synopsis='Utility to generate tar checksums for Docker layers',
  home_page='https://github.com/moby/moby',
  license='Apache-2.0 OR MIT',
)
