# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs ``factor-lang`` attribute is the ``factor-lang-env`` wrapper,
# which unpacks nothing and only assembles the runtime environment around the
# ``factor-unwrapped`` derivation.  Build the real Factor 0.102 release source
# directly instead, following the Nixpkgs bootstrap steps for the unwrapped
# package.
_UNPACK = Shell(
  Text(
    r'''archive=$(mktemp -d)
python3 -m zipfile -e "$src" "$archive"
cp -a "$archive/factor/." .
rm -rf "$archive"
chmod -R u+w .'''
  )
)

_PATCH = Shell(
  Text(
    r"""sed -i -e '/GIT_LABEL :=/c GIT_LABEL := heads/master-'$(< git-id) GNUmakefile"""
  )
)

_BUILD = Shell(
  Text(
    r'''export XDG_CACHE_HOME="${TMPDIR:-/tmp}/.cache"
mkdir -p "$XDG_CACHE_HOME"
make linux-x86-64 -j"${SODS_JOBS:-1}" CC=gcc CXX=g++
./factor -i="$PWD/boot.unix-x86.64.image"
./factor -script -e='"unix-x86.64" USING: system bootstrap.image memory ; make-image save 0 exit'
./factor -i="$PWD/boot.unix-x86.64.image"'''
  )
)

_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/lib/factor" "$out/bin"
cp -r factor.image factor libfactor.a libfactor-ffi-test.so \
    boot.unix-x86.64.image LICENSE.txt README.md basis core extra misc \
    "$out/lib/factor"
cat > "$out/bin/factor" <<'EOF'
#!/bin/sh
exec "$(dirname "$0")/../lib/factor/factor" "$@"
EOF
chmod 755 "$out/bin/factor"'''
  )
)

nix_factor_lang_env = package(
  name='factor-lang-env',
  version='0.102',
  source=origin(
    name='factor-src-0.102.zip',
    sha256='1d9s5simaqqs305cjp8c6glbj18s6gnws2siaai40nhqvfmyn03d',
    url='https://downloads.factorcode.org/releases/0.102/factor-src-0.102.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('patch', (_PATCH,)),
    Phase('build', (_BUILD,)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Concatenative, stack-based programming language',
  home_page='https://factorcode.org/',
  license='BSD-2-Clause',
)
