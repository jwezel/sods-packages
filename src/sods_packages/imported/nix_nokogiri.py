# Manually packaged from the upstream RubyGems precompiled release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_nokogiri = package(
  name='nokogiri',
  version='1.20.0',
  source=origin(
    name='nokogiri-1.20.0-x86_64-linux-gnu.gem',
    sha256='0miza4g2rjzxcbbvij2p17rvbnxlywnpnmgb8qrz8rasgj1ja5sl',
    url='https://rubygems.org/downloads/nokogiri-1.20.0-x86_64-linux-gnu.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Efficient XML/HTML parser for Ruby',
  home_page='https://nokogiri.org/',
  license='MIT',
)
