# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_jq import nix_jq

# Nixpkgs' nix-prefetch-docker is a shell script stored in the Nixpkgs tree and
# installed with makeWrapper (no upstream release tarball).  Fetch the script
# from the pinned Nixpkgs revision and wrap it with the bash, coreutils and jq
# inputs.  The script invokes the nix and skopeo commands at runtime when
# present in PATH.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
jq=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^jq=//p' | head -n 1)
for value in "$bash" "$coreutils" "$jq"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-docker: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/nix-prefetch-docker"
chmod 755 "$out/libexec/nix-prefetch-docker"
cat > "$out/bin/nix-prefetch-docker" <<EOF
#!$bash/bin/sh
export PATH='$jq/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/nix-prefetch-docker' "\$@"
EOF
chmod 755 "$out/bin/nix-prefetch-docker"'''
  )
)

nix_nix_prefetch_docker = package(
  name='nix-prefetch-docker',
  version='0',
  source=origin(
    name='nix-prefetch-docker',
    sha256='02hg7ynalhb9393z4xa9am6m4mdg9zi4kyymczlp73klayn6rbg5',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/build-support/docker/nix-prefetch-docker'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, nix_jq),
  impure_host_toolchain=True,
  synopsis='Script used to obtain source hashes for dockerTools.pullImage',
  home_page='',
  license='MIT',
)
