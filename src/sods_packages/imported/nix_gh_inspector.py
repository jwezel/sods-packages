# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_gh_inspector = package(
  name='gh_inspector',
  version='1.1.3',
  source=origin(
    name='gh_inspector-1.1.3.gem',
    sha256='0f8r9byajj3bi2c7c5sqrc7m0zrv3nblfcd4782lw5l73cbsgk04',
    url='https://rubygems.org/downloads/gh_inspector-1.1.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Search through GitHub issues for your project for existing issues about a Ruby Error.',
  home_page='https://github.com/orta/gh_inspector',
  license='MIT',
)
