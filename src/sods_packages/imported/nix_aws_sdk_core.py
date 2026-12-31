# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_aws_eventstream import nix_aws_eventstream
from sods_packages.imported.nix_aws_partitions import nix_aws_partitions
from sods_packages.imported.nix_aws_sigv4 import nix_aws_sigv4
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_jmespath_1_6_2 import nix_jmespath_1_6_2
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_sdk_core = package(
  name='aws-sdk-core',
  version='3.224.0',
  source=origin(
    name='aws-sdk-core-3.224.0.gem',
    sha256='1b0pi1iibp644dn78g53s7hs7gcxghfa7h8rz3lvz8ivykisl5y6',
    url='https://rubygems.org/downloads/aws-sdk-core-3.224.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_aws_eventstream,
    nix_aws_partitions,
    nix_aws_sigv4,
    nix_base64_0_3_0,
    nix_jmespath_1_6_2,
    nix_logger_1_7_0,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Provides API clients for AWS. This gem is part of the official AWS SDK for Ruby.',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
