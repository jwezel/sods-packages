# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs recipe has no root ``src``: it lays out two interior derivations
# (a Go server and nine yarn-built web clients) that SODS cannot reproduce
# without an offline yarn cache and node_modules mirrors.  The upstream release
# pipeline publishes the same layout as a linux-amd64 tarball, so install the
# official release instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
cp -a "$src/." "$out/"
chmod -R u+w "$out"'''
  )
)

nix_corteza = package(
  name='corteza',
  version='2026.9.0',
  source=origin(
    name='corteza-2026.9.0-linux-amd64.tar.gz',
    sha256='sha256-UcJywRZAE+K6cWpnaHIr+xbNL9egC7GYnxuRSFB9TLM=',
    url=(
      'https://releases.cortezaproject.org/files/'
      'corteza-2026.9.0-linux-amd64.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Low-code platform',
  home_page='https://cortezaproject.org/',
  license='Apache-2.0',
)
