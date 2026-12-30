# Manually adjusted to use the Ruby gem build system for the upstream gem.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ruby_progressbar = package(
  name='ruby-progressbar',
  version='1.13.0',
  source=origin(
    name='ruby-progressbar-1.13.0.gem',
    sha256='0cwvyb7j47m7wihpfaq7rc47zwwx9k4v7iqd9s1xch5nm53rrz40',
    url='https://rubygems.org/gems/ruby-progressbar-1.13.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Ruby/ProgressBar is an extremely flexible text progress bar library for Ruby',
  home_page='https://github.com/jfelchner/ruby-progressbar',
  license='MIT',
)
