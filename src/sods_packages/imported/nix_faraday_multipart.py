# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_multipart_post import nix_multipart_post
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_multipart = package(
  name='faraday-multipart',
  version='1.1.0',
  source=origin(
    name='faraday-multipart-1.1.0.gem',
    sha256='0l87r9jg06nsh24gwwd1jdnxb1zq89ffybnxab0dd90nfcf0ysw5',
    url='https://rubygems.org/downloads/faraday-multipart-1.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_multipart_post,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Perform multipart-post requests using Faraday.',
  home_page='https://github.com/lostisland/faraday-multipart',
  license='MIT',
)
