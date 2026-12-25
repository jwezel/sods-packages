# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Upstream publishes a static musl release binary; use it instead of building
# the Rust crate without vendored Cargo sources.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
install -m755 "$src" "$out/bin/nurl"
'''
  )
)

nix_nurl = package(
  name='nurl',
  version='0.4.1',
  source=origin(
    name='nurl-x86_64-unknown-linux-musl',
    sha256='1b7nh3qmrbyslrx6l2h6aqyvvkxqhqdn71wnhd9g8pyy7l7ywz5x',
    url=(
      'https://github.com/nix-community/nurl/releases/download/'
      'v0.4.1/nurl-x86_64-unknown-linux-musl'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Generate Nix fetcher calls from repository URLs',
  home_page='https://github.com/nix-community/nurl',
  license='MPL-2.0',
)
