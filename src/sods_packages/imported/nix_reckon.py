# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs import file
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_abbrev import nix_abbrev
from sods_packages.imported.nix_chronic import nix_chronic
from sods_packages.imported.nix_highline import nix_highline
from sods_packages.imported.nix_libyaml import nix_libyaml
from sods_packages.imported.nix_rchardet import nix_rchardet
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby_csv import nix_ruby_csv
from sods_packages.imported.nix_ruby_matrix import nix_ruby_matrix

nix_reckon = package(
  name='reckon',
  version='0.11.1',
  source=origin(
    name='reckon-0.11.1.gem',
    sha256='1y4iqjmgzj9nrp22pmayia54mpb4d6ga85q9xzqir7mhcd2bdca1',
    url='https://rubygems.org/downloads/reckon-0.11.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_abbrev,
    nix_chronic,
    nix_highline,
    nix_rchardet,
    nix_ruby_csv,
    nix_ruby_matrix,
    nix_libyaml,
    file,
  ),
  impure_host_toolchain=True,
  synopsis='Flexibly import bank account CSV files into Ledger for command line accounting',
  home_page='https://github.com/cantino/reckon',
  license='MIT',
)
