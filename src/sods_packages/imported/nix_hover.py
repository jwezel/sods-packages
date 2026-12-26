# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_go_toolchain_hover import nix_go_toolchain_hover
from sods_packages.imported.nix_hover_go_modules import nix_hover_go_modules

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-hover)
GO_MODULES=$(input_path hover-go-modules)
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
go build -o hover .'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp hover "$out/bin/hover"
chmod 755 "$out/bin/hover"'''
  )
)

nix_hover = package(
  name='hover',
  version='0.47.2',
  source=origin(
    name='source',
    sha256='sha256-xS4qfsGZAt560dxHpwEnAWdJCd5vuTdX+7fpUGrSqhw=',
    url='https://github.com/go-flutter-desktop/hover/archive/refs/tags/v0.47.2.tar.gz',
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
    nix_hover_go_modules,
  ),
  impure_host_toolchain=True,
  synopsis='Build tool to run Flutter applications on desktop',
  home_page='https://github.com/go-flutter-desktop/hover',
  license='BSD-3-Clause',
)
