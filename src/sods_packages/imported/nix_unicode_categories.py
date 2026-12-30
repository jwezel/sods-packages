# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_categories = package(
  name='unicode-categories',
  version='1.7.0',
  source=origin(
    name='unicode-categories-1.7.0.gem',
    sha256='0prakys8s56hh56q2r4gm2iigq9wk4ywwpv9ywcyi4xr9k2pliy3',
    url='https://rubygems.org/downloads/unicode-categories-1.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Unicode character categories',
  home_page='https://github.com/janlelis/unicode-categories',
  license='MIT',
)
