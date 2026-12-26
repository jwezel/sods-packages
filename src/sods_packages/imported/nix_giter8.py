# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_giter8_java_deps import nix_giter8_java_deps
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

# Nixpkgs builds giter8 as a launcher script around a coursier-fetched jar set
# (binaryBytecode, no source build).  Provide the same launcher around the
# pinned Maven jars and a JRE input.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
DEPS=$(input_path giter8-java-deps)
if [ -z "$JDK" ] || [ -z "$DEPS" ]; then
  echo "giter8: missing openjdk-bin-alda or giter8-java-deps input" >&2
  exit 1
fi
mkdir -p "$out/bin"
cat > "$out/bin/g8" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -cp "$DEPS/share/java/*" giter8.Giter8 "\$@"
EOF
chmod 755 "$out/bin/g8"'''
  )
)

nix_giter8 = package(
  name='giter8',
  version='0.18.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_giter8_java_deps,
    nix_openjdk_bin_alda,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='A command line tool to apply templates defined on GitHub',
  home_page='https://www.foundweekends.org/giter8/',
  license='Apache-2.0',
)
