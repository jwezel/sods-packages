# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_bigdecimal = package(
  name='bigdecimal',
  version='4.1.2',
  source=origin(
    name='bigdecimal-4.1.2.gem',
    sha256='1g9zi8c4i7g8zz0c3hxrw6mblrjvgn7akys60clb9si7c1k1gljk',
    url='https://rubygems.org/downloads/bigdecimal-4.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Arbitrary-precision decimal floating-point number library',
  home_page='https://github.com/ruby/bigdecimal',
  license='Ruby',
)
