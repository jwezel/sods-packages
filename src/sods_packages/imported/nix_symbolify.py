# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_characteristics import nix_characteristics
from sods_packages.imported.nix_ruby import nix_ruby

nix_symbolify = package(
  name='symbolify',
  version='1.4.0',
  source=origin(
    name='symbolify-1.4.0.gem',
    sha256='0cjalbjgw50bwna2gyjczx42nszifslijy43bmiahn4dw76jz653',
    url='https://rubygems.org/downloads/symbolify-1.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_characteristics,
  ),
  impure_host_toolchain=True,
  synopsis='Turn Unicode string descriptions into a compact symbol',
  home_page='https://github.com/janlelis/symbolify',
  license='MIT',
)
