# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_middleware = package(
  name='faraday_middleware',
  version='1.2.1',
  source=origin(
    name='faraday_middleware-1.2.1.gem',
    sha256='1s990pnapb3vci9c00bklqc7jjix4i2zhxn2zf1lfk46xv47hnyl',
    url='https://rubygems.org/downloads/faraday_middleware-1.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_faraday_1_10_4,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Various middleware for Faraday',
  home_page='https://github.com/lostisland/faraday_middleware',
  license='MIT',
)
