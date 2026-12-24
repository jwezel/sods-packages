# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_arf import nix_arf

# Nixpkgs builds arfWrapper with makeBinaryWrapper over arf.  Recreate the
# wrapper script around the SODS arf package instead of importing the
# source-less wrapper derivation.
_INSTALL = Shell(
  Text(
    'arf=$(printf \'%s\\n\' "${SODS_INPUTS:-}" | sed -n \'s/^arf=//p\')\n'
    '[ -n "$arf" ] || arf=$(printf \'%s\\n\' "${SODS_INPUTS:-}" '
    '| sed -n \'s/^arf-0.7.2=//p\')\n'
    'mkdir -p "$out/bin"\n'
    '{\n'
    '  printf \'%s\\n\' \'#!/bin/sh\'\n'
    '  printf \'exec "%s/bin/arf" "$@"\\n\' "$arf"\n'
    '} > "$out/bin/arf"\n'
    'chmod 755 "$out/bin/arf"'
  )
)

nix_arf_wrapper = package(
  name='arf-wrapper',
  version='0.7.2',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_arf,),
  impure_host_toolchain=True,
  synopsis='Alternative R Frontend — a modern R console written in Rust',
  home_page='https://github.com/eitsupi/arf',
  license='MIT',
  needs_source_dir=False,
)
