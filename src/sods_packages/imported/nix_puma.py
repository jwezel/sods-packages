# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_nio4r import nix_nio4r
from sods_packages.imported.nix_ruby import nix_ruby

nix_puma = package(
  name='puma',
  version='7.2.1',
  source=origin(
    name='puma-7.2.1.gem',
    sha256='1c0l2jb2d75zdw7diqhh6sciwlxcwfacshp107af0cnmmff0xgyp',
    url='https://rubygems.org/downloads/puma-7.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_nio4r,
  ),
  impure_host_toolchain=True,
  synopsis='A Ruby/Rack web server built for parallelism.',
  home_page='https://puma.io',
  license='BSD-3-Clause',
)
