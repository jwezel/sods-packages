# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_aws_sdk_core import nix_aws_sdk_core
from sods_packages.imported.nix_aws_sdk_kms import nix_aws_sdk_kms
from sods_packages.imported.nix_aws_sigv4 import nix_aws_sigv4
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_sdk_s3 = package(
  name='aws-sdk-s3',
  version='1.186.1',
  source=origin(
    name='aws-sdk-s3-1.186.1.gem',
    sha256='00sq22mfibxq3rjy9c4vj1s8yjszv8988di7z7rs8v62my53nw2v',
    url='https://rubygems.org/downloads/aws-sdk-s3-1.186.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_aws_sdk_core,
    nix_aws_sdk_kms,
    nix_aws_sigv4,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Official AWS Ruby gem for Amazon Simple Storage Service (Amazon S3). This gem is part of the AWS SDK for Ruby.',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
