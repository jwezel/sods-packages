# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the Burp Suite JAR in a source-less buildFHSEnv, so the
# metadata importer cannot see a source.  Fetch the same upstream JAR and
# install a launcher that runs it with the flags the FHS script passes.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/burpsuite" "$out/bin"
cp "$src" "$out/lib/burpsuite/burpsuite.jar"
cat > "$out/bin/burpsuite" <<EOF
#!/bin/sh
exec java -jar "$out/lib/burpsuite/burpsuite.jar" \
  --suppress-jre-check \
  --disable-check-for-updates-dialog \
  --disable-auto-update \
  "\$@"
EOF
chmod 755 "$out/bin/burpsuite"'''
  )
)

nix_burpsuite = package(
  name='burpsuite',
  version='2026.10.1',
  source=origin(
    name='burpsuite.jar',
    sha256='1if30rjwg7jwgiwq0ln8w2xah21ydhmgrlh9ra8knr5i6xjhiaz8',
    url=(
      'https://portswigger-cdn.net/burp/releases/download?'
      'product=desktop&version=2026.10.1&type=Jar'
    ),
    urls=(
      'https://portswigger.net/burp/releases/download?'
      'product=desktop&version=2026.10.1&type=Jar',
      'https://web.archive.org/web/https://portswigger.net/burp/releases/download?'
      'product=desktop&version=2026.10.1&type=Jar',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Integrated platform for performing security testing of web applications',
  home_page='https://portswigger.net/burp/',
  license='Unfree',
)
