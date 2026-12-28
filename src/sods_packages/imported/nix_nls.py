# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_nickel import nix_nickel
from sods_packages.imported.nix_oniguruma import nix_oniguruma

# Nixpkgs defines nls as a source-less symlinkJoin over nickel's ``nls``
# output.  Recreate that aggregate by copying the Nickel LSP binary from the
# imported nickel package's nls output.  The binary carries an oniguruma rpath
# from the Nickel build, so declare that library as an input as well.
_INSTALL = Shell(
  Text(
    r'''set -eu
nls_path=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^nickel-nls=//p' | head -n 1)
[ -n "$nls_path" ] || {
  echo 'nls: nickel nls output is missing' >&2
  exit 1
}
mkdir -p "$out"
cp -a "$nls_path/." "$out/"
chmod -R u+w "$out"'''
  )
)

nix_nls = package(
  name='nls',
  version='1.18.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_nickel, nix_oniguruma),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Language server for the Nickel programming language',
  home_page='https://nickel-lang.org/',
  license='MIT',
)
