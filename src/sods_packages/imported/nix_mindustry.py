# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

# Nixpkgs builds Mindustry from three separate GitHub checkouts (Mindustry,
# Arc and soloud) with a custom Gradle dependency cache and native jnigen
# build, so the recipe exposes no single source tree for the importer.  The
# upstream release publishes standalone desktop and server jars; package those
# directly with the pinned OpenJDK launcher, as with the other Java releases.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
if [ -z "$JDK" ]; then
  echo 'mindustry: missing openjdk-bin-alda input' >&2
  exit 1
fi
server=$(printf '%s\n' "${SODS_SOURCES:-}" | sed -n 's/^server-release.jar=//p' | head -n 1)
if [ -z "$server" ]; then
  echo 'mindustry: missing server-release.jar source' >&2
  exit 1
fi
mkdir -p "$out/share" "$out/bin"
cp "$src" "$out/share/mindustry.jar"
cp "$server" "$out/share/mindustry-server.jar"
cat > "$out/bin/mindustry" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -jar "$out/share/mindustry.jar" "\$@"
EOF
cat > "$out/bin/mindustry-server" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -jar "$out/share/mindustry-server.jar" "\$@"
EOF
chmod 755 "$out/bin/mindustry" "$out/bin/mindustry-server"'''
  )
)

nix_mindustry = package(
  name='mindustry',
  version='160.8',
  source=origin(
    name='Mindustry.jar',
    sha256='6dd6da921d5021a84823456e05b477ee8de8511990d40de850b37dd0905152f2',
    url='https://github.com/Anuken/Mindustry/releases/download/v160.8/Mindustry.jar',
  ),
  sources=(
    origin(
      name='server-release.jar',
      sha256='faeaf247a8b622de940181a96cb21cb20692d3c3da4e8ac3f79cb4af5059aa6c',
      url=(
        'https://github.com/Anuken/Mindustry/releases/download/v160.8/'
        'server-release.jar'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_openjdk_bin_alda,),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Sandbox tower defense game',
  home_page='https://mindustrygame.github.io/',
  license='GPL-3.0-or-later',
)
