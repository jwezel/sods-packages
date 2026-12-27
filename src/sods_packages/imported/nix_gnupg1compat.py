# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_gnupg import nix_gnupg

# Nixpkgs builds this package with a custom builder script and no source of its
# own.  It symlinks every output of the GNU Privacy Guard input and recreates
# the historical gpg/gpgv names by stripping the trailing "2".
_INSTALL = Shell(
  Text(
    r'''set -eu
gnupg=
gnupg_info=
gnupg_man=
gnupg_doc=
while IFS='=' read -r name path; do
  case "$name" in
    gnupg) gnupg=$path ;;
    gnupg-info) gnupg_info=$path ;;
    gnupg-man) gnupg_man=$path ;;
    gnupg-doc) gnupg_doc=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$gnupg" ]; then
  echo 'gnupg1compat: missing gnupg input' >&2
  exit 1
fi

link_output() {
  output=$1
  source=$2
  if [ -z "$source" ]; then
    return 0
  fi
  for entry in "$source"/*; do
    [ -e "$entry" ] || [ -L "$entry" ] || continue
    ln -s "$entry" "$output/$(basename "$entry")"
  done
}

link_output "$out" "$gnupg"
link_output "$info" "$gnupg_info"
link_output "$man" "$gnupg_man"
link_output "$doc" "$gnupg_doc"

rm -rf "$out/bin"
mkdir -p "$out/bin"
for entry in "$gnupg"/bin/*; do
  [ -e "$entry" ] || [ -L "$entry" ] || continue
  ln -s "$entry" "$out/bin/$(basename "$entry")"
done
for file in "$out"/bin/*2; do
  [ -x "$file" ] || continue
  target=${file%2}
  [ -e "$target" ] && continue
  ln -s -- "${file##*/}" "$target"
done'''
  )
)

nix_gnupg1compat = package(
  name='gnupg1compat',
  version='2.4.9',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  outputs=('out', 'info', 'man', 'doc'),
  inputs=(nix_gnupg,),
  impure_host_toolchain=True,
  synopsis='Modern release of the GNU Privacy Guard, a GPL OpenPGP implementation with symbolic links for gpg and gpgv',
  home_page='https://gnupg.org',
  license='GPL-3.0-or-later',
)
