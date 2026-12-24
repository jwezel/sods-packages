# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_arocc import nix_arocc

# Nixpkgs builds arocc-wrapper with cc-wrapper around the arocc compiler.
# Recreate the small launcher and the ``cc`` alias around the SODS arocc
# package instead of importing the source-less wrapper derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
arocc=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^arocc=//p' | head -n 1)
[ -n "$arocc" ] || {
  echo 'arocc-wrapper: arocc input is missing' >&2
  exit 1
}
mkdir -p "$out/bin"
{
  printf '%s\n' '#!/bin/sh'
  printf 'exec "%s/bin/arocc" "$@"\n' "$arocc"
} > "$out/bin/arocc"
chmod 755 "$out/bin/arocc"
ln -s arocc "$out/bin/cc"'''
  )
)

nix_arocc_wrapper = package(
  name='arocc-wrapper',
  version='0-unstable-2026-04-02',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_arocc,),
  impure_host_toolchain=True,
  synopsis='C compiler written in Zig (wrapper script)',
  home_page='http://aro.vexu.eu/',
  license='MIT OR Unicode-3.0',
  needs_source_dir=False,
)
