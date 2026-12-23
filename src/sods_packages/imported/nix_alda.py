# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_alda_go_modules import nix_alda_go_modules
from sods_packages.imported.nix_alda_java_deps import nix_alda_java_deps
from sods_packages.imported.nix_go_toolchain_alda import nix_go_toolchain_alda
from sods_packages.imported.nix_kotlin_toolchain_alda import nix_kotlin_toolchain_alda
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

_BUILD = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
GO=$(input_path go-toolchain-alda)
JDK=$(input_path openjdk-bin-alda)
KOTLIN=$(input_path kotlin-toolchain-alda)
GO_MODULES=$(input_path alda-go-modules)
JAVA_DEPS=$(input_path alda-java-deps)
export GOROOT="$GO"
export JAVA_HOME="$JDK"
export PATH="$GO/bin:$JDK/bin:$KOTLIN/bin:$PATH"
export GOPROXY="file://$GO_MODULES"
export GOSUMDB=off
export GOTOOLCHAIN=local
export GOFLAGS=-mod=mod
export CGO_ENABLED=0
export GOPATH="$PWD/.gopath"
export GOMODCACHE="$PWD/.gomodcache"
export HOME="$PWD"
cd client
go generate main.go
go build -tags netgo -ldflags "-w -extldflags '-static'" -o ../alda .
cd ..
CP=""
for jar in "$JAVA_DEPS"/share/java/*.jar \
  "$KOTLIN"/lib/kotlin-stdlib.jar \
  "$KOTLIN"/lib/kotlin-stdlib-jdk7.jar \
  "$KOTLIN"/lib/kotlin-stdlib-jdk8.jar \
  "$KOTLIN"/lib/kotlin-reflect.jar \
  "$KOTLIN"/lib/annotations-13.0.jar; do
  CP="${CP:+$CP:}$jar"
done
kotlinc player/src/main/kotlin -jvm-target 1.8 -classpath "$CP" -d alda-player.jar
mkdir -p fat
(cd fat && "$JDK/bin/jar" xf ../alda-player.jar)
for jar in "$JAVA_DEPS"/share/java/*.jar \
  "$KOTLIN"/lib/kotlin-stdlib.jar \
  "$KOTLIN"/lib/kotlin-stdlib-jdk7.jar \
  "$KOTLIN"/lib/kotlin-stdlib-jdk8.jar \
  "$KOTLIN"/lib/kotlin-reflect.jar \
  "$KOTLIN"/lib/annotations-13.0.jar; do
  (cd fat && "$JDK/bin/jar" xf "$jar")
done
cp -L player/src/main/resources/VERSION player/src/main/resources/log4j2.xml fat/
rm -f fat/META-INF/*.SF fat/META-INF/*.DSA fat/META-INF/*.RSA
(cd fat && "$JDK/bin/jar" cfe ../alda-player-fat.jar io.alda.player.MainKt .)'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
mkdir -p "$out/bin" "$out/share"
cp alda "$out/bin/alda"
cp alda-player-fat.jar "$out/share/alda-player-fat.jar"
cat > "$out/bin/alda-player" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -jar "$out/share/alda-player-fat.jar" "\$@"
EOF
chmod 755 "$out/bin/alda" "$out/bin/alda-player"'''
  )
)

nix_alda = package(
  name='alda',
  version='2.3.2',
  source=origin(
    name='source',
    sha256='sha256-qOEYBWU9xL62MyLSsJ0wtNea2eRhd/3ZT27j3gmNzQI=',
    url='https://codeload.github.com/alda-lang/alda/tar.gz/refs/tags/release-2.3.2',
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
    nix_alda_go_modules,
    nix_alda_java_deps,
    nix_go_toolchain_alda,
    nix_kotlin_toolchain_alda,
    nix_openjdk_bin_alda,
  ),
  impure_host_toolchain=True,
  synopsis='Music programming language for musicians',
  home_page='https://alda.io',
  license='EPL-2.0',
)
