# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
tar xzf "$src" -C "$out" --strip-components=1'''
  )
)

nix_openjdk_bin_alda = package(
  name='openjdk-bin-alda',
  version='17.0.9+9',
  source=origin(
    name='OpenJDK17U-jdk_x64_linux_hotspot_17.0.9_9.tar.gz',
    sha256='7b175dbe0d6e3c9c23b6ed96449b018308d8fc94a5ecd9c0df8b8bc376c3c18a',
    url='https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.9%2B9/OpenJDK17U-jdk_x64_linux_hotspot_17.0.9_9.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='OpenJDK for Alda',
  home_page='https://openjdk.java.net/',
  license='GPL-2.0-only',
)
