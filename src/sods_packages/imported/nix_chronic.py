# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_chronic = package(
  name='chronic',
  version='0.10.2',
  source=origin(
    name='chronic-0.10.2.gem',
    sha256='1hrdkn4g8x7dlzxwb1rfgr8kw3bp4ywg5l4y4i9c2g5cwv62yvvn',
    url='https://rubygems.org/downloads/chronic-0.10.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Natural language date/time parsing.',
  home_page='http://github.com/mojombo/chronic',
  license='MIT',
)
