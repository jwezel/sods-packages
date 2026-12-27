# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_colorize = package(
  name='colorize',
  version='0.8.0',
  source=origin(
    name='colorize-0.8.0.gem',
    sha256='1mmi9wr55gb84jfpyhpx975d2c8dhdsjjys88kc6f2r66brxmh23',
    url='https://rubygems.org/downloads/colorize-0.8.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Ruby gem for colorizing text using ANSI escape sequences',
  home_page='http://github.com/fazibear/colorize',
  license='GPL-2.0',
)
