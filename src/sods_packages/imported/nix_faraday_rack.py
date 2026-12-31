# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_rack = package(
  name='faraday-rack',
  version='1.0.0',
  source=origin(
    name='faraday-rack-1.0.0.gem',
    sha256='1h184g4vqql5jv9s9im6igy00jp6mrah2h14py6mpf9bkabfqq7g',
    url='https://rubygems.org/downloads/faraday-rack-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for Rack',
  home_page='https://github.com/lostisland/faraday-rack',
  license='MIT',
)
