# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

# Nixpkgs installs the prebuilt selenium standalone jar and wraps it with a
# JRE; there is no source checkout.  Use a prebuilt JDK binary instead of the
# OpenJDK source build so the package stays cheap to build.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
JDK=$(input_path openjdk-bin-alda)
if [ -z "$JDK" ]; then
  echo "selenium-server-standalone: missing openjdk-bin-alda input" >&2
  exit 1
fi
libdir="$out/share/lib/selenium-server-standalone-3.141.59"
mkdir -p "$libdir" "$out/bin"
cp "$src" "$libdir/selenium-server-standalone-3.141.59.jar"
cat > "$out/bin/selenium-server" <<EOF
#!/bin/sh
exec "$JDK/bin/java" -cp "$libdir/selenium-server-standalone-3.141.59.jar" org.openqa.grid.selenium.GridLauncherV3 "\$@"
EOF
chmod 755 "$out/bin/selenium-server"'''
  )
)

nix_selenium_server_standalone = package(
  name='selenium-server-standalone',
  version='3.141.59',
  source=origin(
    name='selenium-server-standalone-3.141.59.jar',
    sha256='1jzkx0ahsb27zzzfvjqv660x9fz2pbcddgmhdzdmasxns5vipxxc',
    url=(
      'https://selenium-release.storage.googleapis.com/3.141/'
      'selenium-server-standalone-3.141.59.jar'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_openjdk_bin_alda,
  ),
  impure_host_toolchain=True,
  synopsis='Selenium Server for remote WebDriver',
  home_page='http://www.seleniumhq.org/',
  license='Apache-2.0',
)
