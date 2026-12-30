# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines system-sendmail with writeText: a source-less shell script
# that dispatches to the system sendmail.  Recreate the same wrapper under
# $out/bin/sendmail instead of importing the source-less derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
sed "s#{{MYPATH}}#$out/bin/sendmail#" > "$out/bin/sendmail" <<'EOF'
#!/bin/sh

if command -v sendmail > /dev/null 2>&1 && [ "$(command -v sendmail)" != "{{MYPATH}}" ]; then
  exec sendmail "$@"
elif [ -x /run/wrappers/bin/sendmail ]; then
  exec /run/wrappers/bin/sendmail "$@"
elif [ -x /run/current-system/sw/bin/sendmail ]; then
  exec /run/current-system/sw/bin/sendmail "$@"
else
  echo "Unable to find system sendmail." >&2
  exit 1
fi
EOF
chmod 755 "$out/bin/sendmail"'''
  )
)

nix_system_sendmail = package(
  name='system-sendmail',
  version='1.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='A sendmail wrapper that calls the system sendmail',
  home_page='',
  license='MIT',
  needs_source_dir=False,
)
