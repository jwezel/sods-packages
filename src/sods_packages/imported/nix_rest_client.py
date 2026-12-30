# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_domain_name_ruby import nix_domain_name_ruby
from sods_packages.imported.nix_http_accept import nix_http_accept
from sods_packages.imported.nix_http_cookie import nix_http_cookie
from sods_packages.imported.nix_mime_types_3_5_2 import nix_mime_types_3_5_2
from sods_packages.imported.nix_mime_types_data import nix_mime_types_data
from sods_packages.imported.nix_netrc import nix_netrc
from sods_packages.imported.nix_openssl_3_3_3 import nix_openssl_3_3_3
from sods_packages.imported.nix_ruby import nix_ruby

nix_rest_client = package(
  name='rest-client',
  version='2.1.0',
  source=origin(
    name='rest-client-2.1.0.gem',
    sha256='1qs74yzl58agzx9dgjhcpgmzfn61fqkk33k1js2y5yhlvc5l19im',
    url='https://rubygems.org/downloads/rest-client-2.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_domain_name_ruby,
    nix_http_accept,
    nix_http_cookie,
    nix_mime_types_3_5_2,
    nix_mime_types_data,
    nix_netrc,
    nix_openssl_3_3_3,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Simple HTTP and REST client for Ruby',
  home_page='https://github.com/rest-client/rest-client',
  license='MIT',
)
