# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_git_version_bump import nix_git_version_bump
from sods_packages.imported.nix_polyglot import nix_polyglot
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_treetop import nix_treetop

nix_lvmsync = package(
  name='lvmsync',
  version='3.3.2',
  source=origin(
    name='lvmsync-3.3.2.gem',
    sha256='02mdrvfibvab4p4yrdzxvndhy8drss3ri7izybcwgpbyc7isk8mv',
    url='https://rubygems.org/downloads/lvmsync-3.3.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_git_version_bump,
    nix_polyglot,
    nix_treetop,
  ),
  impure_host_toolchain=True,
  synopsis='Optimised synchronisation of LVM snapshots over a network',
  home_page='https://theshed.hezmatt.org/lvmsync/',
  license='GPL-3.0',
)
