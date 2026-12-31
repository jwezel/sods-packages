# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_partitions = package(
  name='aws-partitions',
  version='1.1107.0',
  source=origin(
    name='aws-partitions-1.1107.0.gem',
    sha256='0h25l48fy06yba48ymsflda93yclk0335kdcnf74f5axsah84qfn',
    url='https://rubygems.org/downloads/aws-partitions-1.1107.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Provides interfaces to enumerate AWS partitions, regions, and services.',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
