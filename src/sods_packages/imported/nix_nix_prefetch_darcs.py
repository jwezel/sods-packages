# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils, gawk
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_jq import nix_jq

# Nixpkgs' nix-prefetch-darcs is a shell script stored in the Nixpkgs tree and
# installed with makeWrapper (no upstream release tarball).  Fetch the script
# from the pinned Nixpkgs revision and wrap it with the bash, coreutils, gawk
# and jq inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
gawk=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gawk=//p' | head -n 1)
jq=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^jq=//p' | head -n 1)
for value in "$bash" "$coreutils" "$gawk" "$jq"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-darcs: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/nix-prefetch-darcs"
chmod 755 "$out/libexec/nix-prefetch-darcs"
cat > "$out/bin/nix-prefetch-darcs" <<EOF
#!$bash/bin/sh
export PATH='$gawk/bin':'$jq/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/nix-prefetch-darcs' "\$@"
EOF
chmod 755 "$out/bin/nix-prefetch-darcs"'''
  )
)

nix_nix_prefetch_darcs = package(
  name='nix-prefetch-darcs',
  version='27.05',
  source=origin(
    name='nix-prefetch-darcs',
    sha256='0lqz6sqp3x5hyvygisndbwldwglk9g20zp1y5hz3yx4dg5j8ij2m',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/build-support/fetchdarcs/nix-prefetch-darcs'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, gawk, nix_jq),
  impure_host_toolchain=True,
  synopsis='Script used to obtain source hashes for fetchdarcs',
  home_page='',
  license='MIT',
)
