# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ruby_csv = package(
  name='ruby-csv',
  version='3.3.5',
  source=origin(
    name='csv-3.3.5.gem',
    sha256='0gz7r2kazwwwyrwi95hbnhy54kwkfac5swh2gy5p5vw36fn38lbf',
    url='https://rubygems.org/downloads/csv-3.3.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='CSV Reading and Writing',
  home_page='https://github.com/ruby/csv',
  license='Ruby',
)
