# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_fossil import nix_fossil
from sods_packages.imported.nix_gnugrep import nix_gnugrep
from sods_packages.imported.nix_gnused import nix_gnused

# Nixpkgs' nix-prefetch-fossil is a shell script stored in the Nixpkgs tree and
# installed with makeWrapper (no upstream release tarball).  Fetch the script
# from the pinned Nixpkgs revision and wrap it with the bash, coreutils, fossil
# and grep/sed inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
fossil=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^fossil=//p' | head -n 1)
gnugrep=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnugrep=//p' | head -n 1)
gnused=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnused=//p' | head -n 1)
for value in "$bash" "$coreutils" "$fossil" "$gnugrep" "$gnused"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-fossil: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/nix-prefetch-fossil"
chmod 755 "$out/libexec/nix-prefetch-fossil"
cat > "$out/bin/nix-prefetch-fossil" <<EOF
#!$bash/bin/sh
export PATH='$fossil/bin':'$gnugrep/bin':'$gnused/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/nix-prefetch-fossil' "\$@"
EOF
chmod 755 "$out/bin/nix-prefetch-fossil"'''
  )
)

nix_nix_prefetch_fossil = package(
  name='nix-prefetch-fossil',
  version='27.05',
  source=origin(
    name='nix-prefetch-fossil',
    sha256='079yi9kqcvc1dfs9l46w28cmqqmb9w50iz0sbbfsa5g9arxlh61w',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/build-support/fetchfossil/nix-prefetch-fossil'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, nix_fossil, nix_gnugrep, nix_gnused),
  impure_host_toolchain=True,
  synopsis='Script used to obtain source hashes for fetchfossil',
  home_page='',
  license='MIT',
)
