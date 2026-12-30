# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_highline_3_1_1 = package(
  name='highline-3.1.1',
  version='3.1.1',
  source=origin(
    name='highline-3.1.1.gem',
    sha256='1q0f7izfi542sp93gl276spm0xyws1kpqxm0alrwwmz06mz4i0ks',
    url='https://rubygems.org/downloads/highline-3.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='High-level IO library for command-line interfaces',
  home_page='https://github.com/JEG2/highline',
  license='Ruby',
)
