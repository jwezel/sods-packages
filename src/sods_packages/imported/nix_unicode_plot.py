# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_enumerable_statistics import nix_enumerable_statistics
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_plot = package(
  name='unicode_plot',
  version='0.0.5',
  source=origin(
    name='unicode_plot-0.0.5.gem',
    sha256='0fzpg1zizf19xgfzqw6lmb38xir423wwxb2mjsb3nym6phvn5kli',
    url='https://rubygems.org/downloads/unicode_plot-0.0.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_enumerable_statistics,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Plotting library for terminal using Unicode characters',
  home_page='https://github.com/red-data-tools/unicode_plot.rb',
  license='MIT',
)
