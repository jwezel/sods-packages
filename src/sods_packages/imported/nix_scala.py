# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda

# Nixpkgs splits scala into a ``bare`` derivation that carries the Scala 3
# release tarball and a wrapper that only symlinks its ``bin`` scripts, so the
# importer cannot see a source on the ``scala`` attribute.  Install the bare
# release directly and point the launchers at the SODS JDK.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=
jdk=
while IFS='=' read -r name path; do
  case "$name" in
    bash) bash=$path ;;
    openjdk-bin-alda) jdk=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$bash" ] || [ -z "$jdk" ]; then
  echo 'scala: missing bash or openjdk-bin-alda input' >&2
  exit 1
fi
mkdir -p "$out"
tar xzf "$src" -C "$out" --strip-components=1
for name in scala scalac scaladoc; do
  wrapper="$out/bin/$name"
  {
    printf '#!%s/bin/bash\n' "$bash"
    printf 'export JAVA_HOME=%s\n' "$jdk"
    printf 'export PATH=%s/bin:"$PATH"\n' "$jdk"
    tail -n +2 "$wrapper"
  } > "$wrapper.new"
  mv "$wrapper.new" "$wrapper"
  chmod 755 "$wrapper"
done'''
  )
)

nix_scala = package(
  name='scala',
  version='3.9.0',
  source=origin(
    name='scala3-3.9.0.tar.gz',
    sha256='0cdvnsrr529hd95ixm1vcmjdxmisin94nx2bdqjj19nd7vixxkcf',
    url='https://github.com/scala/scala3/releases/download/3.9.0/scala3-3.9.0.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    bash,
    nix_openjdk_bin_alda,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Scala 3 compiler, also known as Dotty',
  home_page='https://scala-lang.org/',
  license='Apache-2.0',
)
