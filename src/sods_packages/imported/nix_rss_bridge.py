# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs overrides installPhase to copy the PHP application tree into $out;
# the repository ships no Makefile.
_INSTALL = Shell(Text('mkdir -p "$out"\n' 'cp -R ./* "$out"\n'))

nix_rss_bridge = package(
  name='rss-bridge',
  version='2026-09-30',
  source=origin(
    name='source',
    sha256='1ckghqk37xs71vb4pd00g0rz31zp46anvf9ha6zgjgwvxq4iywj0',
    url='https://github.com/RSS-Bridge/rss-bridge/archive/2026-09-30.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='RSS feed for websites missing it',
  home_page='https://github.com/RSS-Bridge/rss-bridge',
  license='Unlicense',
)
