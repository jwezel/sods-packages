# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes arduino as a source-less buildFHSEnv wrapper around
# arduino-core-unwrapped, whose ant/JDK source build is not available in SODS.
# Upstream publishes the official self-contained linux64 IDE archive for the
# same release; install that tree and expose its launcher.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/share/arduino" "$out/bin"\n'
    'cp -a . "$out/share/arduino/"\n'
    'chmod -R u+w "$out/share/arduino"\n'
    'ln -s ../share/arduino/arduino "$out/bin/arduino"'
  )
)

nix_arduino = package(
  name='arduino',
  version='1.8.19',
  source=origin(
    name='arduino-1.8.19-linux64.tar.xz',
    sha256='16xw8l2ygdhh2ar4f67m6z7k2ig37sh504ya5yz2008w3pfbss7b',
    url='https://downloads.arduino.cc/arduino-1.8.19-linux64.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Open-source electronics prototyping platform',
  home_page='https://www.arduino.cc/',
  license='GPL-2.0',
)
