# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_ruby import nix_ruby

nix_tzinfo = package(
  name='tzinfo',
  version='2.0.6',
  source=origin(
    name='tzinfo-2.0.6.gem',
    sha256='16w2g84dzaf3z13gxyzlzbf748kylk5bdgg3n1ipvkvvqy685bwd',
    url='https://rubygems.org/downloads/tzinfo-2.0.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_concurrent_ruby,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Provides access to time zone data and rules',
  home_page='https://tzinfo.github.io',
  license='MIT',
)
