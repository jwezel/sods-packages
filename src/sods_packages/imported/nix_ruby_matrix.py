# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ruby_matrix = package(
  name='ruby-matrix',
  version='0.4.2',
  source=origin(
    name='matrix-0.4.2.gem',
    sha256='1h2cgkpzkh3dd0flnnwfq6f3nl2b1zff9lvqz8xs853ssv5kq23i',
    url='https://rubygems.org/downloads/matrix-0.4.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='An implementation of Matrix and Vector classes.',
  home_page='https://github.com/ruby/matrix',
  license='Ruby',
)
