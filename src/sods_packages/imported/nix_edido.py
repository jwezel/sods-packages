# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bc, coreutils, diffutils, findutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds edido with writeShellApplication around the Nixpkgs-local
# edido.sh script.  Fetch the script from the pinned Nixpkgs revision and
# provide the same runtime inputs instead of importing the source-less
# writeShellApplication derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
cp "$src" "$out/bin/edido"
chmod 755 "$out/bin/edido"'''
  )
)

nix_edido = package(
  name='edido',
  version='0',
  source=origin(
    name='edido.sh',
    sha256='1l082qs5x7l68pfi1jvch9m41cc25r7qpkb57j3pf7l7wllr3z3j',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/ed/edido/edido.sh'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(bc, coreutils, diffutils, findutils),
  impure_host_toolchain=True,
  synopsis='Tool to apply display configuration from boot.kernelParams',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
