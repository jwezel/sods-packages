# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rake_13_4_2 = package(
  name='rake-13.4.2',
  version='13.4.2',
  source=origin(
    name='rake-13.4.2.gem',
    sha256='009p524zl0p0kfa65nii8wdmaigkmawv9pbvlcffky7islmmp0nb',
    url='https://rubygems.org/downloads/rake-13.4.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Rake is a Make-like program implemented in Ruby',
  home_page='https://github.com/ruby/rake',
  license='MIT',
)
