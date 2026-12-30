# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_activesupport import nix_activesupport
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_bigdecimal import nix_bigdecimal
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_connection_pool import nix_connection_pool
from sods_packages.imported.nix_ethon import nix_ethon
from sods_packages.imported.nix_ferrum_0_18_0 import nix_ferrum_0_18_0
from sods_packages.imported.nix_ffi import nix_ffi
from sods_packages.imported.nix_fiddle import nix_fiddle
from sods_packages.imported.nix_get_process_mem import nix_get_process_mem
from sods_packages.imported.nix_i18n import nix_i18n
from sods_packages.imported.nix_libyaml import nix_libyaml
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_nokogiri import nix_nokogiri
from sods_packages.imported.nix_ostruct import nix_ostruct
from sods_packages.imported.nix_public_suffix import nix_public_suffix
from sods_packages.imported.nix_rexml import nix_rexml
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby_progressbar import nix_ruby_progressbar
from sods_packages.imported.nix_sys_proctable import nix_sys_proctable
from sods_packages.imported.nix_typhoeus import nix_typhoeus
from sods_packages.imported.nix_tzinfo import nix_tzinfo
from sods_packages.imported.nix_webrick import nix_webrick
from sods_packages.imported.nix_websocket_driver import nix_websocket_driver
from sods_packages.imported.nix_websocket_extensions import nix_websocket_extensions
from sods_packages.imported.nix_xmlrpc import nix_xmlrpc
from sods_packages.imported.nix_yajl_ruby import nix_yajl_ruby

nix_wpscan = package(
  name='wpscan',
  version='4.1.0',
  source=origin(
    name='wpscan-4.1.0.gem',
    sha256='0pm9mlgajr2maf84b3cfbf0srgdvmkb9fclinddfhvqiczw7yipy',
    url='https://rubygems.org/downloads/wpscan-4.1.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_activesupport,
    nix_addressable,
    nix_base64_0_3_0,
    nix_bigdecimal,
    nix_concurrent_ruby,
    nix_connection_pool,
    nix_ethon,
    nix_ferrum_0_18_0,
    nix_ffi,
    nix_fiddle,
    nix_get_process_mem,
    nix_i18n,
    nix_libyaml,
    nix_logger_1_7_0,
    nix_nokogiri,
    nix_ostruct,
    nix_public_suffix,
    nix_rexml,
    nix_ruby,
    nix_ruby_progressbar,
    nix_sys_proctable,
    nix_typhoeus,
    nix_tzinfo,
    nix_webrick,
    nix_websocket_driver,
    nix_websocket_extensions,
    nix_xmlrpc,
    nix_yajl_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Black box WordPress vulnerability scanner',
  home_page='https://wpscan.org/',
  license='UnfreeRedistributable',
)
