# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_nanaimo = package(
  name='nanaimo',
  version='0.4.0',
  source=origin(
    name='nanaimo-0.4.0.gem',
    sha256='08q73nchv8cpk28h1sdnf5z6a862fcf4mxy1d58z25xb3dankw7s',
    url='https://rubygems.org/downloads/nanaimo-0.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A library for (de)serialization of ASCII Plists.',
  home_page='https://github.com/CocoaPods/Nanaimo',
  license='MIT',
)
