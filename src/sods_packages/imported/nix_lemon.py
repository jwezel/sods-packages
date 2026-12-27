# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' ``lemon`` recipe has no ``src`` attribute: it fetches the single
# ``lemon.c`` generator source and the ``lempar.c`` parser template directly
# from sqlite.org, compiles the generator with the C compiler and installs the
# binary plus the template.  Mirror that with the real upstream files.
_INSTALL = Shell(
  Text(
    r'''set -eu
lemon=
lempar=
while IFS='=' read -r name path; do
  case "$name" in
    lemon.c) lemon=$path ;;
    lempar.c) lempar=$path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$lemon" ] || [ -z "$lempar" ]; then
  echo 'lemon: missing source files' >&2
  exit 1
fi
"${CC:-cc}" "$lemon" -o lemon
install -Dvm755 lemon "$out/bin/lemon"
install -Dvm644 "$lempar" "$out/bin/lempar.c"'''
  )
)

nix_lemon = package(
  name='lemon',
  version='1.0-unstable-2026-01-04',
  sources=(
    origin(
      name='lemon.c',
      sha256='sha256-TXVOEtRpOhLCyi4C3RMt0lHmMp/y2K5YdL8ND6WPrOY=',
      url='https://www.sqlite.org/src/raw/3fdc16b23f1ea0c91c049b518fc3f75c71843dbfe2b447fcb3cd92d9e4f219f8?at=lemon.c',
    ),
    origin(
      name='lempar.c',
      sha256='sha256-TYKrUJHtpoljeRWZq4Y1rYLlu7LeM/HuUhe3LJZZkVo=',
      url='https://www.sqlite.org/src/raw/b57e1780bf8098dd4a9a5bba537f994276ea825a420f6165153e5894dc2dfb07?at=lempar.c',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='LALR(1) parser generator',
  home_page='http://www.hwaci.com/sw/lemon/',
  license='Public Domain',
  needs_source_dir=False,
)
