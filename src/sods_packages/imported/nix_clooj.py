# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs packages the prebuilt standalone clooj JAR under a custom ``jar``
# attribute instead of ``src``, so the metadata importer sees no source.
# Fetch the same archive.org JAR and recreate the launcher wrapper.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/java" "$out/bin"
cp "$src" "$out/share/java/clooj.jar"
cat > "$out/bin/clooj" <<EOF
#!/bin/sh
exec java -jar "$out/share/java/clooj.jar" "\$@"
EOF
chmod 755 "$out/bin/clooj"'''
  )
)

nix_clooj = package(
  name='clooj',
  version='0.4.4',
  source=origin(
    name='clooj-0.4.4-standalone.jar',
    sha256='0hbc29bg2a86rm3sx9kvj7h7db9j0kbnrb706wsfiyk3zi3bavnd',
    url=(
      'https://archive.org/download/clooj-0.4.4-standalone/'
      'clooj-0.4.4-standalone.jar'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Lightweight IDE for Clojure',
  home_page='https://github.com/arthuredelstein/clooj',
  license='BSD-3-Clause',
)
