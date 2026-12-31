# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_digest_crc import nix_digest_crc
from sods_packages.imported.nix_google_apis_iamcredentials_v1 import nix_google_apis_iamcredentials_v1
from sods_packages.imported.nix_google_apis_storage_v1 import nix_google_apis_storage_v1
from sods_packages.imported.nix_google_cloud_core_1_8_0 import nix_google_cloud_core_1_8_0
from sods_packages.imported.nix_googleauth import nix_googleauth
from sods_packages.imported.nix_mini_mime import nix_mini_mime
from sods_packages.imported.nix_ruby import nix_ruby

nix_google_cloud_storage_1_47_0 = package(
  name='google-cloud-storage-1.47.0',
  version='1.47.0',
  source=origin(
    name='google-cloud-storage-1.47.0.gem',
    sha256='0xpb3s7zr7g647xg66y2mavdargk5ixsfbfdmi4m2jc3khdd0hxm',
    url='https://rubygems.org/downloads/google-cloud-storage-1.47.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_addressable,
    nix_digest_crc,
    nix_google_apis_iamcredentials_v1,
    nix_google_apis_storage_v1,
    nix_google_cloud_core_1_8_0,
    nix_googleauth,
    nix_mini_mime,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='google-cloud-storage is the official library for Google Cloud Storage.',
  home_page='https://github.com/googleapis/google-cloud-ruby/tree/master/google-cloud-storage',
  license='Apache-2.0',
)
