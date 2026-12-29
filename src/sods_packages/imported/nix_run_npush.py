# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_npush import nix_npush

# Nixpkgs builds run-npush with symlinkJoin of npush and a writeShellScriptBin
# wrapper, so there is no upstream source to fetch.  Recreate the joined
# output and the generated wrapper around the SODS npush package.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p')
npush=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^npush=//p')
if [ -z "$bash" ] || [ -z "$npush" ]; then
  echo 'run-npush: missing bash or npush input' >&2
  exit 1
fi
cp -a "$npush/." "$out/"
chmod -R u+w "$out"
mkdir -p "$out/bin"
cat > "$out/bin/run-npush" <<WRAPPER
#!$bash/bin/bash
set -euo pipefail
CWD=\$(pwd)

if [ -d "./levels" ]; then
  echo "Directory ./levels found; skipping levelset copy"
else
  echo "Directory ./levels not found; copying the official levelset to the current directory"
  mkdir -p ./levels
  cp "$npush/share/npush/levels/"* levels/
  chmod 644 levels/*
fi
echo "Now calling npush"
exec "$npush/bin/npush"
WRAPPER
chmod 755 "$out/bin/run-npush"'''
  )
)

nix_run_npush = package(
  name='run-npush',
  version='0.7',
  build_system=trivial_build_system,
  needs_source_dir=False,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    bash,
    nix_npush,
  ),
  impure_host_toolchain=True,
  synopsis='Wrapper script that runs npush in the current directory',
  home_page='https://npush.sourceforge.net/',
  license='GPL-2.0-or-later',
)
