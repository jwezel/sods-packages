# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_rchardet = package(
  name='rchardet',
  version='1.8.0',
  source=origin(
    name='rchardet-1.8.0.gem',
    sha256='1isj1b3ywgg2m1vdlnr41lpvpm3dbyarf1lla4dfibfmad9csfk9',
    url='https://rubygems.org/downloads/rchardet-1.8.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Character encoding auto-detection in Ruby.',
  home_page='https://github.com/jmhodges/rchardet',
  license='LGPL-2.1',
)
