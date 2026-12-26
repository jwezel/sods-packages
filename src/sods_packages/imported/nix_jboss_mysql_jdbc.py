# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps mysql_jdbc by symlinking its connector jar into the WildFly
# layout.  Fetch the same upstream archive directly and install the jar.
_INSTALL = Text(
  '''set -eu
mkdir -p "$out/server/default/lib" unpacked
python3 -m zipfile -e "$src" unpacked
jar=$(find unpacked -name 'mysql-connector-j-*.jar' -print -quit)
test -n "$jar"
cp "$jar" "$out/server/default/lib/mysql-connector-java.jar"
'''
)

nix_jboss_mysql_jdbc = package(
  name='jboss-mysql-jdbc',
  version='9.7.0',
  source=origin(
    name='mysql-connector-j-9.7.0.zip',
    sha256='18rx9cpvqw35yj279nrk99jir7dq5yvgjyds8ixazap1vvqqbj26',
    url='https://dev.mysql.com/get/Downloads/Connector-J/mysql-connector-j-9.7.0.zip',
    urls=(
      'https://cdn.mysql.com/Downloads/Connector-J/mysql-connector-j-9.7.0.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='MySQL Connector/J',
  home_page='https://dev.mysql.com/doc/connector-j/en/',
  license='GPL-2.0-only',
)
