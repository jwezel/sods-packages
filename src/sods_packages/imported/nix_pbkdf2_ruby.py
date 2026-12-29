# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_pbkdf2_ruby = package(
  name='pbkdf2-ruby',
  version='0.2.1',
  source=origin(
    name='pbkdf2-ruby-0.2.1.gem',
    sha256='014vb5k8klvh192idqrda2571dxsp7ai2v72hj265zd2awy0zyg1',
    url='https://rubygems.org/downloads/pbkdf2-ruby-0.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='PBKDF2 implementation for Ruby',
  home_page='https://github.com/emerose/pbkdf2-ruby',
  license='MIT',
)
