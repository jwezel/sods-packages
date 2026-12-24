# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_cargo import nix_cargo
from sods_packages.imported.nix_cargo_auditable import nix_cargo_auditable

# Nixpkgs builds cargo-auditable-cargo-wrapper with a source-less runCommand
# that wraps cargo with `cargo auditable` and cargo-auditable on PATH.
# Recreate that launcher around the SODS cargo and cargo-auditable packages.
_INSTALL = Shell(
  Text(
    r'''set -eu
cargo_path=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^cargo=//p' | head -n 1)
auditable_path=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^cargo-auditable=//p' | head -n 1)
[ -n "$cargo_path" ] || {
  echo 'cargo-auditable-cargo-wrapper: cargo input is missing' >&2
  exit 1
}
[ -n "$auditable_path" ] || {
  echo 'cargo-auditable-cargo-wrapper: cargo-auditable input is missing' >&2
  exit 1
}
mkdir -p "$out/bin"
{
  printf '%s\n' '#!/bin/sh'
  printf 'export CARGO_AUDITABLE_IGNORE_UNSUPPORTED=1\n'
  printf 'export PATH="%s/bin:%s/bin${PATH:+:$PATH}"\n' "$auditable_path" "$cargo_path"
  printf 'exec "%s/bin/cargo" auditable "$@"\n' "$cargo_path"
} > "$out/bin/cargo"
chmod 755 "$out/bin/cargo"'''
  )
)

nix_cargo_auditable_cargo_wrapper = package(
  name='cargo-auditable-cargo-wrapper',
  version='1.99.1',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_cargo, nix_cargo_auditable),
  impure_host_toolchain=True,
  synopsis='Tool to make production Rust binaries auditable',
  home_page='https://github.com/rust-secure-code/cargo-auditable',
  license='MIT OR Apache-2.0',
  needs_source_dir=False,
)
