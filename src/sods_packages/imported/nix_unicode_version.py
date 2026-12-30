# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_version = package(
  name='unicode-version',
  version='1.1.0',
  source=origin(
    name='unicode-version-1.1.0.gem',
    sha256='0isqdyqix8gh2xkpy9ab7bhwwz4nc7zrv49l0kb0hqd7n3ip9zmg',
    url='https://rubygems.org/downloads/unicode-version-1.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Find the Unicode version of a Ruby version',
  home_page='https://github.com/janlelis/unicode-version',
  license='MIT',
)
