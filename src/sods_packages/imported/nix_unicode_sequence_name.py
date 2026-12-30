# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_unicode_sequence_name = package(
  name='unicode-sequence_name',
  version='1.10.0',
  source=origin(
    name='unicode-sequence_name-1.10.0.gem',
    sha256='1fm57j4yplfsdq5pyxdp7pgp5adisdh8hr1dgvr5g1x076bvis16',
    url='https://rubygems.org/downloads/unicode-sequence_name-1.10.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Unicode sequence names',
  home_page='https://github.com/janlelis/unicode-sequence_name',
  license='MIT',
)
