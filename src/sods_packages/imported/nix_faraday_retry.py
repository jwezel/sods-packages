# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_retry = package(
  name='faraday-retry',
  version='1.0.3',
  source=origin(
    name='faraday-retry-1.0.3.gem',
    sha256='153i967yrwnswqgvnnajgwp981k9p50ys1h80yz3q94rygs59ldd',
    url='https://rubygems.org/downloads/faraday-retry-1.0.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Catches exceptions and retries each request a limited number of times.',
  home_page='https://github.com/lostisland/faraday-retry',
  license='MIT',
)
