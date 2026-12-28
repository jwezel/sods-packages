# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_go_toolchain_treefmt import nix_go_toolchain_treefmt
from sods_packages.imported.nix_packr_go_modules import nix_packr_go_modules

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-treefmt)
GO_MODULES=$(input_path packr-go-modules)
export GOROOT="$GO"
export PATH="$GO/bin:$PATH"
export GOPROXY="file://$GO_MODULES"
export GOSUMDB=off
export GOTOOLCHAIN=local
export GOFLAGS=-mod=mod
export CGO_ENABLED=0
export GOPATH="$PWD/.gopath"
export GOMODCACHE="$PWD/.gomodcache"
export GOCACHE="$PWD/.gocache"
export HOME="$PWD"
go build -o "$PWD/packr.bin" ./packr
cd v2
go build -o "$PWD/../packr2.bin" ./packr2
cd ..'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp packr.bin "$out/bin/packr"
cp packr2.bin "$out/bin/packr2"
chmod 755 "$out/bin/packr" "$out/bin/packr2"'''
  )
)

nix_packr = package(
  name='packr',
  version='2.8.0',
  source=origin(
    name='source',
    sha256='1x78yq2yg0r82h7a67078llni85gk9nbd2ismlbqgppap7fcpyai',
    url='https://github.com/gobuffalo/packr/archive/v2.8.0.tar.gz',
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
    nix_go_toolchain_treefmt,
    nix_packr_go_modules,
  ),
  impure_host_toolchain=True,
  synopsis='Simple and easy to embed static files into Go binaries',
  home_page='https://github.com/gobuffalo/packr',
  license='MIT',
)
