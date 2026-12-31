# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_faraday_1_10_4 import nix_faraday_1_10_4
from sods_packages.imported.nix_http_cookie import nix_http_cookie
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_cookie_jar = package(
  name='faraday-cookie_jar',
  version='0.0.7',
  source=origin(
    name='faraday-cookie_jar-0.0.7.gem',
    sha256='00hligx26w9wdnpgsrf0qdnqld4rdccy8ym6027h5m735mpvxjzk',
    url='https://rubygems.org/downloads/faraday-cookie_jar-0.0.7.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_faraday_1_10_4,
    nix_http_cookie,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Cookie jar middleware for Faraday',
  home_page='https://github.com/miyagawa/faraday-cookie_jar',
  license='MIT',
)
