# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda
from sods_packages.imported.nix_selenium_server_standalone import (
  nix_selenium_server_standalone,
)

# Nixpkgs installs the prebuilt selendroid standalone jar plus the grid plugin
# jar and wraps both with a JDK; there is no source checkout.  Fetch the same
# two jars as sources and recreate the two launchers.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
SELENIUM=$(input_path selenium-server-standalone)
if [ -z "$JDK" ] || [ -z "$SELENIUM" ]; then
  echo "selendroid-standalone: missing jdk or selenium input" >&2
  exit 1
fi
plugin=
while IFS='=' read -r source_name source_path; do
  case "$source_name" in
    selendroid-grid-plugin-*.jar) plugin=$source_path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$plugin" ]; then
  echo "selendroid-standalone: missing grid plugin jar source" >&2
  exit 1
fi
libdir="$out/share/lib/selendroid"
mkdir -p "$libdir" "$out/bin"
cp "$src" "$libdir/selendroid-standalone-0.17.0.jar"
cp "$plugin" "$libdir/selendroid-grid-plugin-0.17.0.jar"
cat > "$out/bin/selendroid" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -jar "$libdir/selendroid-standalone-0.17.0.jar" "\$@"
EOF
cat > "$out/bin/selendroid-selenium" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -Dfile.encoding=UTF-8 -cp "$SELENIUM/share/lib/selenium-server-standalone-3.141.59/selenium-server-standalone-3.141.59.jar:$libdir/selendroid-grid-plugin-0.17.0.jar" org.openqa.grid.selenium.GridLauncherV3 -role hub -capabilityMatcher io.selendroid.grid.SelendroidCapabilityMatcher "\$@"
EOF
chmod 755 "$out/bin/selendroid" "$out/bin/selendroid-selenium"'''
  )
)

nix_selendroid_standalone = package(
  name='selendroid-standalone',
  version='0.17.0',
  source=origin(
    name='selendroid-standalone-0.17.0-with-dependencies.jar',
    sha256='10lxdsgp711pv8r6dk2aagnbvnn1b25zfqjvz7plc73zqhx1dxvw',
    url=(
      'https://github.com/selendroid/selendroid/releases/download/0.17.0/'
      'selendroid-standalone-0.17.0-with-dependencies.jar'
    ),
  ),
  sources=(
    origin(
      name='selendroid-grid-plugin-0.17.0.jar',
      sha256='1x6cjmp2hpghbgbf8vss0qaj2n4sfl29wp3bc4k1s3hnnpccvz70',
      url=(
        'https://search.maven.org/remotecontent?filepath=io/selendroid/'
        'selendroid-grid-plugin/0.17.0/selendroid-grid-plugin-0.17.0.jar'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_openjdk_bin_alda,
    nix_selenium_server_standalone,
  ),
  impure_host_toolchain=True,
  synopsis='Test automation for native or hybrid Android apps and the mobile web',
  home_page='https://selendroid.github.io/selendroid.io/',
  license='Apache-2.0',
)
