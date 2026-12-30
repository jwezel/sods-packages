# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ethon import nix_ethon
from sods_packages.imported.nix_ruby import nix_ruby

nix_typhoeus = package(
  name='typhoeus',
  version='1.6.0',
  source=origin(
    name='typhoeus-1.6.0.gem',
    sha256='079k9j2alxxqn8r3vfm1anwp16v9s5f27p01k3i4g59p7v143k5s',
    url='https://rubygems.org/downloads/typhoeus-1.6.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ethon,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='A libcurl wrapper for Ruby',
  home_page='https://github.com/typhoeus/typhoeus',
  license='MIT',
)
