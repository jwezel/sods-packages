# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_ruby2_keywords = package(
  name='ruby2_keywords',
  version='0.0.5',
  source=origin(
    name='ruby2_keywords-0.0.5.gem',
    sha256='1vz322p8n39hz3b4a9gkmz9y7a5jaz41zrm2ywf31dvkqm03glgz',
    url='https://rubygems.org/downloads/ruby2_keywords-0.0.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Shim library for Module#ruby2_keywords',
  home_page='https://github.com/ruby/ruby2_keywords',
  license='Ruby BSD-2-Clause',
)
