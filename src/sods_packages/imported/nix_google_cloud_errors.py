# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_cloud_errors = package(
  name='google-cloud-errors',
  version='1.5.0',
  source=origin(
    name='google-cloud-errors-1.5.0.gem',
    sha256='0jvv9w8s4dqc4ncfa6c6qpdypz2wj8dmgpjd44jq2qhhij5y4sxm',
    url='https://rubygems.org/downloads/google-cloud-errors-1.5.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='google-cloud-errors defines error classes for google-cloud-ruby.',
  home_page='https://github.com/googleapis/google-cloud-ruby/tree/master/google-cloud-errors',
  license='Apache-2.0',
)
