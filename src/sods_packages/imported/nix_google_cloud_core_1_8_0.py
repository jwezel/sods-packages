# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_google_cloud_env import nix_google_cloud_env
from sods_packages.imported.nix_google_cloud_errors import nix_google_cloud_errors
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_cloud_core_1_8_0 = package(
  name='google-cloud-core-1.8.0',
  version='1.8.0',
  source=origin(
    name='google-cloud-core-1.8.0.gem',
    sha256='1kw10897ardky1chwwsb8milygzcdi8qlqlhcnqwmkw9y75yswp5',
    url='https://rubygems.org/downloads/google-cloud-core-1.8.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_google_cloud_env,
    nix_google_cloud_errors,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='google-cloud-core is the internal shared library for google-cloud-ruby.',
  home_page='https://github.com/googleapis/google-cloud-ruby/tree/master/google-cloud-core',
  license='Apache-2.0',
)
