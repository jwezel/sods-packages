# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_paint = package(
  name='paint',
  version='1.0.1',
  source=origin(
    name='paint-1.0.1.gem',
    sha256='1z1fqyyc2jiv6yabv467h652cxr2lmxl5gqqg7p14y28kdqf0nhj',
    url='https://rubygems.org/downloads/paint-1.0.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Terminal painter!',
  home_page='https://github.com/janlelis/paint',
  license='MIT',
)
