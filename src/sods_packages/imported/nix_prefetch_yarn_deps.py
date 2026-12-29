# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_nodejs import nix_nodejs

# Use a distinct store name so the prebuilt runtime is rebuilt from the already
# fetched nodejs tarball instead of conflicting with an invalid store leftover.
_NODEJS = nix_nodejs.override(name='nodejs-prebuilt')

# Nixpkgs builds prefetch-yarn-deps from its own build-support JS helpers and
# the @yarnpkg/lockfile tarball without a single upstream source tarball.
# Fetch the same inputs directly and recreate the install phase.
_INSTALL = Shell(
  Text(
    r'''set -eu
common=
index=
while IFS= read -r line; do
  case "$line" in
    common.js=*) common=${line#common.js=} ;;
    index.js=*) index=${line#index.js=} ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$common" ] || [ -z "$index" ]; then
  echo 'prefetch-yarn-deps: missing JS helper source' >&2
  exit 1
fi
node=$(command -v node)
mkdir -p "$out/bin" "$out/libexec"
tar -xzf "$src" --strip-components=1 -C "$out/libexec" package/index.js
mv "$out/libexec/index.js" "$out/libexec/yarnpkg-lockfile.js"
cp "$common" "$out/libexec/common.js"
cp "$index" "$out/libexec/index.js"
sed -i "1s|^#!/usr/bin/env node$|#!$node|" "$out/libexec/index.js"
chmod 755 "$out/libexec/index.js"
ln -s ../libexec/index.js "$out/bin/prefetch-yarn-deps"'''
  )
)

_NIXPKGS = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
  'pkgs/build-support/node/fetch-yarn-deps/'
)

nix_prefetch_yarn_deps = package(
  name='prefetch-yarn-deps',
  version='27.05',
  source=origin(
    name='lockfile-1.1.0.tgz',
    sha256='sha512-GpSwvyXOcOOlV70vbnzjj4fW5xW/FdUF6nQEt1ENy7m4ZCczi1+/buVUPAqmGfqznsORNFzUMjctTIp8a9tuCQ==',
    url='https://registry.yarnpkg.com/@yarnpkg/lockfile/-/lockfile-1.1.0.tgz',
  ),
  sources=(
    origin(
      name='common.js',
      sha256='0wkxy6n90zcjw3zd3sh40b5d0cz2dak411m6likh30i9v9fn976b',
      url=_NIXPKGS + 'common.js',
    ),
    origin(
      name='index.js',
      sha256='sha256-3tcDDG5wm2WULPwVzOOqPVdvXi/Sqo1kcFY2bZ61YAY=',
      url=_NIXPKGS + 'index.js',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(_NODEJS,),
  impure_host_toolchain=True,
  needs_source_dir=False,
  synopsis='Prefetch yarn dependencies for offline builds',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
