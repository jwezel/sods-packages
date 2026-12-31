# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_uber = package(
  name='uber',
  version='0.1.0',
  source=origin(
    name='uber-0.1.0.gem',
    sha256='1p1mm7mngg40x05z52md3mbamkng0zpajbzqjjwmsyw0zw3v9vjv',
    url='https://rubygems.org/downloads/uber-0.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A gem-authoring framework.',
  home_page='https://github.com/apotonick/uber',
  license='MIT',
)
