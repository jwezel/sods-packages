# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_abbrev = package(
  name='abbrev',
  version='0.1.2',
  source=origin(
    name='abbrev-0.1.2.gem',
    sha256='0hj2qyx7rzpc7awhvqlm597x7qdxwi4kkml4aqnp5jylmsm4w6xd',
    url='https://rubygems.org/downloads/abbrev-0.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Calculates a set of unique abbreviations for a given set of strings',
  home_page='https://github.com/ruby/abbrev',
  license='Ruby',
)
