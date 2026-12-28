# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_go_toolchain_treefmt import nix_go_toolchain_treefmt
from sods_packages.imported.nix_treefmt_go_modules import nix_treefmt_go_modules

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-treefmt)
GO_MODULES=$(input_path treefmt-go-modules)
export GOROOT="$GO"
export PATH="$GO/bin:$PATH"
export GOPROXY="file://$GO_MODULES"
export GOSUMDB=off
export GOTOOLCHAIN=local
export GOFLAGS="-mod=mod -trimpath"
export CGO_ENABLED=0
export GOPATH="$PWD/.gopath"
export GOMODCACHE="$PWD/.gomodcache"
export GOCACHE="$PWD/.gocache"
export HOME="$PWD"
go build -o treefmt \
  -ldflags "-s -w -buildid= -X github.com/numtide/treefmt/v2/build.Name=treefmt -X github.com/numtide/treefmt/v2/build.Version=v2.6.0" \
  .'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp treefmt "$out/bin/treefmt"
chmod 755 "$out/bin/treefmt"'''
  )
)

nix_treefmt = package(
  name='treefmt',
  version='2.6.0',
  source=origin(
    name='source',
    sha256='sha256-WWAK8DxJNoNONDX/Lyak4PkvetVTKPtUtwg2LS7Qe6s=',
    url='https://github.com/numtide/treefmt/archive/v2.6.0.tar.gz',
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
    nix_treefmt_go_modules,
  ),
  impure_host_toolchain=True,
  synopsis='One CLI to format the code tree',
  home_page='https://github.com/numtide/treefmt',
  license='MIT',
)
