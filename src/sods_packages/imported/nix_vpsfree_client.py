# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_activesupport import nix_activesupport
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_connection_pool import nix_connection_pool
from sods_packages.imported.nix_curses_1_4_6 import nix_curses_1_4_6
from sods_packages.imported.nix_domain_name_ruby import nix_domain_name_ruby
from sods_packages.imported.nix_haveapi_client import nix_haveapi_client
from sods_packages.imported.nix_highline_3_1_1 import nix_highline_3_1_1
from sods_packages.imported.nix_http_accept import nix_http_accept
from sods_packages.imported.nix_http_cookie import nix_http_cookie
from sods_packages.imported.nix_i18n import nix_i18n
from sods_packages.imported.nix_mime_types_3_5_2 import nix_mime_types_3_5_2
from sods_packages.imported.nix_mime_types_data import nix_mime_types_data
from sods_packages.imported.nix_netrc import nix_netrc
from sods_packages.imported.nix_openssl_3_3_3 import nix_openssl_3_3_3
from sods_packages.imported.nix_require_all import nix_require_all
from sods_packages.imported.nix_rest_client import nix_rest_client
from sods_packages.imported.nix_ruby_progressbar import nix_ruby_progressbar
from sods_packages.imported.nix_tzinfo import nix_tzinfo
from sods_packages.imported.nix_vpsadmin_client import nix_vpsadmin_client
from sods_packages.imported.nix_ruby import nix_ruby

nix_vpsfree_client = package(
  name='vpsfree-client',
  version='0.19.0',
  source=origin(
    name='vpsfree-client-0.19.0.gem',
    sha256='0cl6r20r7hksd3g6sjqrgi9x21ykbvv170vszf2l06a8ifrrqlk7',
    url='https://rubygems.org/downloads/vpsfree-client-0.19.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_activesupport,
    nix_concurrent_ruby,
    nix_connection_pool,
    nix_curses_1_4_6,
    nix_domain_name_ruby,
    nix_haveapi_client,
    nix_highline_3_1_1,
    nix_http_accept,
    nix_http_cookie,
    nix_i18n,
    nix_mime_types_3_5_2,
    nix_mime_types_data,
    nix_netrc,
    nix_openssl_3_3_3,
    nix_require_all,
    nix_rest_client,
    nix_ruby_progressbar,
    nix_tzinfo,
    nix_vpsadmin_client,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Ruby API and CLI for the vpsFree.cz API',
  home_page='https://github.com/vpsfreecz/vpsfree-client',
  license='GPL-3.0',
)
