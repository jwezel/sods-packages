# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda
from sods_packages.imported.nix_scalafix_java_deps import nix_scalafix_java_deps

# Nixpkgs builds scalafix as a launcher script around a coursier-fetched jar
# set (dontUnpack, binaryBytecode).  Recreate the launcher from the pinned
# jar set and JRE.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
DEPS=$(input_path scalafix-java-deps)
if [ -z "$JDK" ] || [ -z "$DEPS" ]; then
  echo 'scalafix: missing openjdk-bin-alda or scalafix-java-deps input' >&2
  exit 1
fi
mkdir -p "$out/bin"
cat > "$out/bin/scalafix" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -cp "$DEPS/share/java/*" scalafix.cli.Cli "\$@"
EOF
chmod 755 "$out/bin/scalafix"'''
  )
)

nix_scalafix = package(
  name='scalafix',
  version='0.12.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_openjdk_bin_alda,
    nix_scalafix_java_deps,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Refactoring and linting tool for Scala',
  home_page='https://scalacenter.github.io/scalafix/',
  license='BSD-3-Clause',
)
