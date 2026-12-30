# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_unicode_categories import nix_unicode_categories
from sods_packages.imported.nix_ruby import nix_ruby

nix_characteristics = package(
  name='characteristics',
  version='1.4.0',
  source=origin(
    name='characteristics-1.4.0.gem',
    sha256='1zhgx2h89kfm1xdgfw78vyw6mgwca1nqd67hk13pfz8ffkig2ziq',
    url='https://rubygems.org/downloads/characteristics-1.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_unicode_categories,
  ),
  impure_host_toolchain=True,
  synopsis='Character characteristics for Ruby strings',
  home_page='https://github.com/janlelis/characteristics',
  license='MIT',
)
