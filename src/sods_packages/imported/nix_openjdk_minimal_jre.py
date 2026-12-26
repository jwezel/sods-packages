# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds the minimal JRE by running ``jlink`` against the JDK's jmods
# with only the requested modules.  The JDK itself is built from source in
# Nixpkgs, but the same upstream OpenJDK 11 release is available as the
# Eclipse Temurin binary distribution, so trim it directly instead of pulling
# in the full JDK source build closure.
_INSTALL = Shell(
  Text(
    r'''set -eu
work=$(mktemp -d)
jdk="$work/jdk"
mkdir -p "$jdk" "$out"
tar xzf "$src" -C "$jdk" --strip-components=1
"$jdk/bin/jlink" --module-path "$jdk/jmods" --add-modules java.base \
  --output "$work/jre"
cp -a "$work/jre/." "$out/"
rm -rf "$work"'''
  )
)

nix_openjdk_minimal_jre = package(
  name='openjdk-minimal-jre',
  version='11.0.33.1+1',
  source=origin(
    name='OpenJDK11U-jdk_x64_linux_hotspot_11.0.33.1_1.tar.gz',
    sha256='3119b6dd17543e8e61fd0186f9325414bf2601270bf1edf8a314b9a51c5fb89d',
    url=(
      'https://github.com/adoptium/temurin11-binaries/releases/download/'
      'jdk-11.0.33.1%2B1/OpenJDK11U-jdk_x64_linux_hotspot_11.0.33.1_1.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Minimal JRE for OpenJDK 11.0.33.1+1',
  home_page='https://openjdk.java.net/',
  license='GPL-2.0-only',
)
