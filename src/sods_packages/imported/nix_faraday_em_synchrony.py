# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_em_synchrony = package(
  name='faraday-em_synchrony',
  version='1.0.0',
  source=origin(
    name='faraday-em_synchrony-1.0.0.gem',
    sha256='1vgrbhkp83sngv6k4mii9f2s9v5lmp693hylfxp2ssfc60fas3a6',
    url='https://rubygems.org/downloads/faraday-em_synchrony-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for EM::Synchrony',
  home_page='https://github.com/lostisland/faraday-em_synchrony',
  license='MIT',
)
