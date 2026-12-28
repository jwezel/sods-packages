# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils, gawk
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_gnugrep import nix_gnugrep
from sods_packages.imported.nix_gnused import nix_gnused
from sods_packages.imported.nix_jq import nix_jq

# Nixpkgs' nix-prefetch-scripts is a buildEnv aggregation of the shell scripts
# stored in the Nixpkgs tree under pkgs/build-support/fetch*/.  Fetch each
# script from the pinned Nixpkgs revision and install them into one output,
# wrapping each with the bash, coreutils, gawk, grep, sed and jq inputs.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
gawk=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gawk=//p' | head -n 1)
gnugrep=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnugrep=//p' | head -n 1)
gnused=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^gnused=//p' | head -n 1)
jq=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^jq=//p' | head -n 1)
for value in "$bash" "$coreutils" "$gawk" "$gnugrep" "$gnused" "$jq"; do
  if [ -z "$value" ]; then
    echo "nix-prefetch-scripts: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  cp "$path" "$out/libexec/$name"
  chmod 755 "$out/libexec/$name"
  cat > "$out/bin/$name" <<EOF
#!$bash/bin/sh
export PATH='$gawk/bin':'$gnugrep/bin':'$gnused/bin':'$jq/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/sh' '$out/libexec/$name' "\$@"
EOF
  chmod 755 "$out/bin/$name"
done'''
  )
)

nix_nix_prefetch_scripts = package(
  name='nix-prefetch-scripts',
  version='27.05',
  sources=(
    origin(
      name='nix-prefetch-bzr',
      sha256='15rprrpg1bh2k1bcwkp0lz3sn47rbz2nwa77pxaan3whgbwmnafg',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchbzr/nix-prefetch-bzr'
      ),
    ),
    origin(
      name='nix-prefetch-cvs',
      sha256='1yw9y1nhmn3wh475xhasdalf8q5z7wwvlisr5r78l23bv6idvsic',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchcvs/nix-prefetch-cvs'
      ),
    ),
    origin(
      name='nix-prefetch-darcs',
      sha256='0lqz6sqp3x5hyvygisndbwldwglk9g20zp1y5hz3yx4dg5j8ij2m',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchdarcs/nix-prefetch-darcs'
      ),
    ),
    origin(
      name='nix-prefetch-fossil',
      sha256='079yi9kqcvc1dfs9l46w28cmqqmb9w50iz0sbbfsa5g9arxlh61w',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchfossil/nix-prefetch-fossil'
      ),
    ),
    origin(
      name='nix-prefetch-git',
      sha256='17wl4m4yib18gd4a5zvqgvcki68gc65jczb8pffq25vmnk7amdyv',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchgit/nix-prefetch-git'
      ),
    ),
    origin(
      name='nix-prefetch-hg',
      sha256='14khr4m7q518vnbcqyv9ix3bcr557ymqrjvv4dysy9j3k8vmw1ld',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchhg/nix-prefetch-hg'
      ),
    ),
    origin(
      name='nix-prefetch-svn',
      sha256='0fndk1gqb8zsv65q1fsqjiw86k519kldfc7v9gks4jy66cjl6fq0',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchsvn/nix-prefetch-svn'
      ),
    ),
    origin(
      name='nix-prefetch-pijul',
      sha256='1v6sdr4q81hcgzrcbnmsqm81h8ym55yjs4lh6m25m3j5b2kbjz3v',
      url=(
        'https://raw.githubusercontent.com/NixOS/nixpkgs/'
        '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
        'pkgs/build-support/fetchpijul/nix-prefetch-pijul'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, gawk, nix_gnugrep, nix_gnused, nix_jq),
  impure_host_toolchain=True,
  synopsis='Collection of all the nix-prefetch-* scripts which may be used to obtain source hashes',
  home_page='',
  license='MIT',
)
