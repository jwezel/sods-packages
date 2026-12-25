# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_binutils import nix_binutils
from sods_packages.imported.nix_gcc import nix_gcc

# Nixpkgs builds distccMasquerade with masq.nix: a source-less derivation
# that links gcc/g++/cc/c++ and as from the gcc and binutils packages.
# Recreate those masquerade links from the SODS gcc and binutils packages.
_INSTALL = Shell(
  Text(
    r'''set -eu
bin=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gcc=//p' | head -n 1)
bbin=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^binutils=//p' | head -n 1)
if [ -z "$bin" ] || [ -z "$bbin" ]; then
  echo 'distcc-masq-gcc: gcc or binutils input is missing' >&2
  exit 1
fi
mkdir -p "$out/bin"
if [ -f "$bin/bin/gcc" ]; then
  ln -s "$bin/bin/gcc" "$out/bin/gcc"
else
  for candidate in "$bin"/bin/*-gcc; do
    [ -e "$candidate" ] || continue
    ln -sf "$candidate" "$out/bin/gcc"
    ln -sf "$candidate" "$out/bin/cc"
    break
  done
fi
if [ -f "$bin/bin/g++" ]; then
  ln -s "$bin/bin/g++" "$out/bin/g++"
else
  for candidate in "$bin"/bin/*-g++; do
    [ -e "$candidate" ] || continue
    ln -sf "$candidate" "$out/bin/g++"
    ln -sf "$candidate" "$out/bin/c++"
    break
  done
fi
if [ -f "$bbin/bin/as" ]; then
  ln -s "$bbin/bin/as" "$out/bin/as"
else
  for candidate in "$bbin"/bin/*-as; do
    [ -e "$candidate" ] || continue
    ln -sf "$candidate" "$out/bin/as"
    break
  done
fi'''
  )
)

nix_distcc_masquerade = package(
  name='distcc-masq-gcc',
  version='16.2.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_gcc, nix_binutils),
  impure_host_toolchain=True,
  synopsis='distcc compiler masquerade links for gcc and binutils',
  home_page='https://github.com/distcc/distcc',
  license='GPL-2.0-only',
  needs_source_dir=False,
)
