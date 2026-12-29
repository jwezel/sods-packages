# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Nixpkgs builds replace-secret with dontUnpack = true and installs the
# replace-secret.py script shipped inside the Nixpkgs checkout.  Fetch that
# script directly from the pinned Nixpkgs revision, since it has no separate
# upstream release archive, and point its shebang at the packaged Python.
_INSTALL = Shell(
  Text(
    r'''set -eu
python=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^python3-minimal=//p' | head -n 1)
if [ -z "$python" ]; then
  echo 'replace-secret: missing python3-minimal input' >&2
  exit 1
fi
mkdir -p "$out/bin"
sed -e "1s|^#!/usr/bin/env python$|#!$python/bin/python3|" "$src" \
  > "$out/bin/replace-secret"
chmod 755 "$out/bin/replace-secret"
"$out/bin/replace-secret" --help >/dev/null'''
  )
)

nix_replace_secret = package(
  name='replace-secret',
  version='0',
  source=origin(
    name='replace-secret.py',
    sha256='sha256-2xOfRoGggG61vKWyi1iHC03RXeYlGBZO6D6G5ApHHkQ=',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/re/replace-secret/replace-secret.py'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(nix_python3_minimal,),
  impure_host_toolchain=True,
  synopsis='Replace a string in one file with a secret from a second file',
  home_page=(
    'https://github.com/NixOS/nixpkgs/tree/master/pkgs/by-name/re/replace-secret'
  ),
  license='MIT',
)
