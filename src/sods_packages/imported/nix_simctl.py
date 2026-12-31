# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_CFPropertyList import nix_CFPropertyList
from sods_packages.imported.nix_naturally import nix_naturally
from sods_packages.imported.nix_ruby import nix_ruby

nix_simctl = package(
  name='simctl',
  version='1.6.10',
  source=origin(
    name='simctl-1.6.10.gem',
    sha256='0sr3z4kmp6ym7synicyilj9vic7i9nxgaszqx6n1xn1ss7s7g45r',
    url='https://rubygems.org/downloads/simctl-1.6.10.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_CFPropertyList,
    nix_naturally,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Ruby interface to xcrun simctl',
  home_page='https://github.com/plu/simctl',
  license='MIT',
)
