# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_patron = package(
  name='faraday-patron',
  version='1.0.0',
  source=origin(
    name='faraday-patron-1.0.0.gem',
    sha256='19wgsgfq0xkski1g7m96snv39la3zxz6x7nbdgiwhg5v82rxfb6w',
    url='https://rubygems.org/downloads/faraday-patron-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for Patron',
  home_page='https://github.com/lostisland/faraday-patron',
  license='MIT',
)
