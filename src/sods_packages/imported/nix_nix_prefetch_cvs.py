# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_cvs import nix_cvs

# Nixpkgs' nix-prefetch-cvs is a shell script stored in the Nixpkgs tree and
# installed with makeWrapper (no upstream release tarball).  Fetch the script
# from the pinned Nixpkgs revision and wrap it with the bash, coreutils and cvs
# inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
cvs=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^cvs=//p' | head -n 1)
for value in "$bash" "$coreutils" "$cvs"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-cvs: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/nix-prefetch-cvs"
chmod 755 "$out/libexec/nix-prefetch-cvs"
cat > "$out/bin/nix-prefetch-cvs" <<EOF
#!$bash/bin/sh
export PATH='$cvs/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/nix-prefetch-cvs' "\$@"
EOF
chmod 755 "$out/bin/nix-prefetch-cvs"'''
  )
)

nix_nix_prefetch_cvs = package(
  name='nix-prefetch-cvs',
  version='27.05',
  source=origin(
    name='nix-prefetch-cvs',
    sha256='1yw9y1nhmn3wh475xhasdalf8q5z7wwvlisr5r78l23bv6idvsic',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/build-support/fetchcvs/nix-prefetch-cvs'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, nix_cvs),
  impure_host_toolchain=True,
  synopsis='Script used to obtain source hashes for fetchcvs',
  home_page='',
  license='MIT',
)
