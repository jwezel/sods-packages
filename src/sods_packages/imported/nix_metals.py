# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_metals_java_deps import nix_metals_java_deps
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs builds metals as a launcher wrapper around a coursier-fetched jar
# classpath (dontUnpack, binaryBytecode).  The classpath is packaged separately
# as metals-java-deps; recreate the two launchers from the pinned JRE and jar
# set.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
DEPS=$(input_path metals-java-deps)
if [ -z "$JDK" ] || [ -z "$DEPS" ]; then
  echo 'metals: missing openjdk-bin-alda or metals-java-deps input' >&2
  exit 1
fi
required_vm_opts=$(unzip -p "$DEPS/share/java/metals_2.13-1.6.9.jar" META-INF/metals-required-vm-options.txt | tr '\n' ' ')
mkdir -p "$out/bin"
for entry in metals:scala.meta.metals.Main metals-mcp:scala.meta.metals.McpMain; do
  name=${entry%%:*}
  main=${entry#*:}
  cat > "$out/bin/$name" <<EOF
#!/bin/sh
export JAVA_HOME="$JDK"
export PATH="$JDK/bin:\$PATH"
exec "$JDK/bin/java" -XX:+UseG1GC -XX:+UseStringDeduplication -Xss4m -Xms100m $required_vm_opts -cp "$DEPS/share/java/*" $main "\$@"
EOF
  chmod 755 "$out/bin/$name"
done'''
  )
)

nix_metals = package(
  name='metals',
  version='1.6.9',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_metals_java_deps,
    nix_openjdk_bin_alda,
    nix_unzip,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Language server for Scala',
  home_page='https://scalameta.org/metals/',
  license='Apache-2.0',
)
