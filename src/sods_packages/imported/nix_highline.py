# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_highline = package(
  name='highline',
  version='2.1.0',
  source=origin(
    name='highline-2.1.0.gem',
    sha256='1f8cr014j7mdqpdb9q17fp5vb5b8n1pswqaif91s3ylg5x3pygfn',
    url='https://rubygems.org/downloads/highline-2.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='HighLine is a high-level command-line IO library.',
  home_page='https://github.com/JEG2/highline',
  license='Ruby',
)
