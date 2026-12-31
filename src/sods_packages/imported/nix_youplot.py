# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_enumerable_statistics import nix_enumerable_statistics
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby_csv import nix_ruby_csv
from sods_packages.imported.nix_unicode_plot import nix_unicode_plot

nix_youplot = package(
  name='youplot',
  version='0.4.6',
  source=origin(
    name='youplot-0.4.6.gem',
    sha256='1p1vbb7p4h5a4r2rwl64gwv6cmf350grjn97zrpjhvrjih81y3yg',
    url='https://rubygems.org/downloads/youplot-0.4.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_enumerable_statistics,
    nix_ruby,
    nix_ruby_csv,
    nix_unicode_plot,
  ),
  impure_host_toolchain=True,
  synopsis='Command line tool that draws plots on the terminal',
  home_page='https://github.com/red-data-tools/YouPlot',
  license='MIT',
)
