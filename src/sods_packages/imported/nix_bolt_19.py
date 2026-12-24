# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs sources BOLT from a runCommand wrapper around the LLVM monorepo
# tarball; the wrapper hides the fixed-output hash, so the importer cannot
# convert the attribute.  Debian ships the matching 19.1.7 release as a
# prebuilt amd64 package whose only non-host runtime dependency is libz3.
_RUNTIME_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/libz3-unpacked"
mkdir -p "$unpacked" "$out/lib"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/lib/x86_64-linux-gnu/libz3.so.4" "$out/lib/"
chmod -R u+w "$out"'''
  )
)

_BOLT_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/bolt-unpacked"
mkdir -p "$unpacked" "$out/bin" "$out/libexec/bolt"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/lib/llvm-19/bin/llvm-bolt" \
  "$unpacked/usr/lib/llvm-19/bin/llvm-bolt-heatmap" \
  "$unpacked/usr/lib/llvm-19/bin/merge-fdata" \
  "$out/libexec/bolt/"
ln -sf llvm-bolt "$out/libexec/bolt/llvm-boltdiff"
ln -sf llvm-bolt "$out/libexec/bolt/perf2bolt"
chmod -R u+w "$out/libexec"
runtime=
while IFS='=' read -r name path; do
  if [ "$name" = "bolt-19-runtime" ]; then runtime=$path; fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$runtime" ]; then
  echo 'bolt_19: missing bolt-19-runtime input' >&2
  exit 1
fi
for program in llvm-bolt llvm-boltdiff perf2bolt llvm-bolt-heatmap merge-fdata; do
  {
    printf '%s\n' '#!/bin/sh'
    printf 'export LD_LIBRARY_PATH="%s/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$runtime"
    printf 'exec "%s/libexec/bolt/%s" "$@"\n' "$out" "$program"
  } > "$out/bin/$program"
  chmod 755 "$out/bin/$program"
done
for program in llvm-bolt llvm-boltdiff perf2bolt llvm-bolt-heatmap merge-fdata; do
  ln -sf "$program" "$out/bin/$program-19"
done'''
  )
)

nix_bolt_19_runtime = package(
  name='bolt-19-runtime',
  version='4.8.12',
  source=origin(
    name='libz3-4-4.8.12.deb',
    sha256='sha256-YiHKJa1avPvhllgBAp2FqItHdTIDhLS3Ft6Pq3pNL3o=',
    url='https://deb.debian.org/debian/pool/main/z/z3/libz3-4_4.8.12-3.1_amd64.deb',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_RUNTIME_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Z3 runtime library for the Debian BOLT package',
  home_page='https://github.com/Z3Prover/z3',
  license='MIT',
)

nix_bolt_19 = package(
  name='bolt_19',
  version='19.1.7',
  source=origin(
    name='bolt-19-19.1.7.deb',
    sha256='sha256-ELmiV2RapRAFmzKArD8EmnKRvFIwWTeJ9hFgEG+rgbM=',
    url=(
      'https://deb.debian.org/debian/pool/main/l/llvm-toolchain-19/'
      'bolt-19_19.1.7-3~deb12u1_amd64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_BOLT_INSTALL,))),
  inputs=(nix_bolt_19_runtime,),
  impure_host_toolchain=True,
  synopsis='LLVM post-link optimizer',
  home_page='https://github.com/llvm/llvm-project/tree/main/bolt',
  license='Apache-2.0 WITH LLVM-exception OR NCSA',
)
