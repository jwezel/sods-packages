# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_multipart_post = package(
  name='multipart-post',
  version='2.4.1',
  source=origin(
    name='multipart-post-2.4.1.gem',
    sha256='1a5lrlvmg2kb2dhw3lxcsv6x276bwgsxpnka1752082miqxd0wlq',
    url='https://rubygems.org/downloads/multipart-post-2.4.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A multipart form post accessory for Net::HTTP.',
  home_page='https://github.com/socketry/multipart-post',
  license='MIT',
)
