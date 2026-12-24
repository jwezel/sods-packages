# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_arduino_cli_go_modules import nix_arduino_cli_go_modules
from sods_packages.imported.nix_go_toolchain_arduino import nix_go_toolchain_arduino

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-arduino)
GO_MODULES=$(input_path arduino-cli-go-modules)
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
go build -o arduino-cli \
  -ldflags "-s -w -buildid= -X github.com/arduino/arduino-cli/internal/version.versionString=1.6.0 -X github.com/arduino/arduino-cli/internal/version.commit=unknown" \
  .'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp arduino-cli "$out/bin/arduino-cli"
chmod 755 "$out/bin/arduino-cli"'''
  )
)

nix_arduino_cli = package(
  name='arduino-cli',
  version='1.6.0',
  source=origin(
    name='source',
    sha256='sha256-l7fVMI3eLWKLENKmg/2rVZboMKpOaDbuv+CQzvfsyBY=',
    url='https://github.com/arduino/arduino-cli/archive/refs/tags/v1.6.0.tar.gz',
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
    nix_arduino_cli_go_modules,
    nix_go_toolchain_arduino,
  ),
  impure_host_toolchain=True,
  synopsis='Arduino from the command line',
  home_page='https://github.com/arduino/arduino-cli',
  license='GPL-3.0-only OR Apache-2.0',
)
