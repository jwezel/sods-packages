# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_logger_1_7_0 = package(
  name='logger-1.7.0',
  version='1.7.0',
  source=origin(
    name='logger-1.7.0.gem',
    sha256='00q2zznygpbls8asz5knjvvj2brr3ghmqxgr83xnrdj4rk3xwvhr',
    url='https://rubygems.org/downloads/logger-1.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Provides a simple logging utility for outputting messages.',
  home_page='https://github.com/ruby/logger',
  license='Ruby BSD-2-Clause',
)
