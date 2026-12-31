# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_faraday_em_http import nix_faraday_em_http
from sods_packages.imported.nix_faraday_em_synchrony import nix_faraday_em_synchrony
from sods_packages.imported.nix_faraday_excon import nix_faraday_excon
from sods_packages.imported.nix_faraday_httpclient import nix_faraday_httpclient
from sods_packages.imported.nix_faraday_multipart import nix_faraday_multipart
from sods_packages.imported.nix_faraday_net_http import nix_faraday_net_http
from sods_packages.imported.nix_faraday_net_http_persistent import nix_faraday_net_http_persistent
from sods_packages.imported.nix_faraday_patron import nix_faraday_patron
from sods_packages.imported.nix_faraday_rack import nix_faraday_rack
from sods_packages.imported.nix_faraday_retry import nix_faraday_retry
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby2_keywords import nix_ruby2_keywords

nix_faraday_1_10_4 = package(
  name='faraday-1.10.4',
  version='1.10.4',
  source=origin(
    name='faraday-1.10.4.gem',
    sha256='069gmdh5j90v06rbwlqvlhzhq45lxhx74mahz25xd276rm0wb153',
    url='https://rubygems.org/downloads/faraday-1.10.4.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_faraday_em_http,
    nix_faraday_em_synchrony,
    nix_faraday_excon,
    nix_faraday_httpclient,
    nix_faraday_multipart,
    nix_faraday_net_http,
    nix_faraday_net_http_persistent,
    nix_faraday_patron,
    nix_faraday_rack,
    nix_faraday_retry,
    nix_ruby,
    nix_ruby2_keywords,
  ),
  impure_host_toolchain=True,
  synopsis='HTTP/REST API client library.',
  home_page='https://lostisland.github.io/faraday',
  license='MIT',
)
