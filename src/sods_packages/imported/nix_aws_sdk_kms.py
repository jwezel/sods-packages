# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_aws_sdk_core import nix_aws_sdk_core
from sods_packages.imported.nix_aws_sigv4 import nix_aws_sigv4
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_sdk_kms = package(
  name='aws-sdk-kms',
  version='1.101.0',
  source=origin(
    name='aws-sdk-kms-1.101.0.gem',
    sha256='1mv8jc8sbvim2m3y3zxm8z4i5sh4x9ds7y9h5z04qfg7kjvbbn24',
    url='https://rubygems.org/downloads/aws-sdk-kms-1.101.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_aws_sdk_core,
    nix_aws_sigv4,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Official AWS Ruby gem for AWS Key Management Service (KMS). This gem is part of the AWS SDK for Ruby.',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
