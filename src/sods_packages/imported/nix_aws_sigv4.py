# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_aws_eventstream import nix_aws_eventstream
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_sigv4 = package(
  name='aws-sigv4',
  version='1.11.0',
  source=origin(
    name='aws-sigv4-1.11.0.gem',
    sha256='1nx1il781qg58nwjkkdn9fw741cjjnixfsh389234qm8j5lpka2h',
    url='https://rubygems.org/downloads/aws-sigv4-1.11.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_aws_eventstream,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Amazon Web Services Signature Version 4 signing library. Generates sigv4 signature for HTTP requests.',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
