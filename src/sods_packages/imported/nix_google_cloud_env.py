# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_cloud_env = package(
  name='google-cloud-env',
  version='1.6.0',
  source=origin(
    name='google-cloud-env-1.6.0.gem',
    sha256='05gshdqscg4kil6ppfzmikyavsx449bxyj47j33r4n4p8swsqyb1',
    url='https://rubygems.org/downloads/google-cloud-env-1.6.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_faraday_1_10_4,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='google-cloud-env provides information on the Google Cloud Platform hosting environment. Applications can use this library to determine hosting context information such as the project ID, whether App Engine is running, what tags are set on the VM instance, and much more.',
  home_page='https://github.com/googleapis/ruby-cloud-env',
  license='Apache-2.0',
)
