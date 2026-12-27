# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes left4gore as a source-less buildFHSEnv wrapper around a
# let-bound left4gore-unwrapped derivation.  The upstream archive only ships a
# prebuilt 32-bit binary, so install it directly without compiling or patching.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/bin"\n'
    'install -m755 left4gore "$out/bin/left4gore"'
  )
)

nix_left4gore = package(
  name='left4gore',
  version='2.3',
  source=origin(
    name='left4gore-2.3-linux.tar.gz',
    sha256='1n57nh32ybn6kirn8djh0nsjx6m84c0jfi1x8r4w2qr0qky3z7p0',
    url='http://www.left4gore.com/dist/left4gore-2.3-linux.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Memory patcher which adds the gore back into Left 4 Dead 2',
  home_page='http://www.left4gore.com',
  license='',
)
