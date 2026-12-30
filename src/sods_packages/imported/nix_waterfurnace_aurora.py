# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ccutrer_serialport import nix_ccutrer_serialport
from sods_packages.imported.nix_homie_mqtt import nix_homie_mqtt
from sods_packages.imported.nix_mqtt_homie_homeassistant import nix_mqtt_homie_homeassistant
from sods_packages.imported.nix_net_telnet_rfc2217 import nix_net_telnet_rfc2217
from sods_packages.imported.nix_puma import nix_puma
from sods_packages.imported.nix_rackup import nix_rackup
from sods_packages.imported.nix_rmodbus import nix_rmodbus
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_sinatra import nix_sinatra
from sods_packages.imported.nix_uri_1_1_1 import nix_uri_1_1_1

nix_waterfurnace_aurora = package(
  name='waterfurnace_aurora',
  version='1.7.0',
  source=origin(
    name='waterfurnace_aurora-1.7.0.gem',
    sha256='1j6zrdsqjvn7d6kngcyqh28d7jp6mkmr381d7ixkh4v5wangjgqi',
    url='https://rubygems.org/downloads/waterfurnace_aurora-1.7.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_ccutrer_serialport,
    nix_homie_mqtt,
    nix_mqtt_homie_homeassistant,
    nix_net_telnet_rfc2217,
    nix_puma,
    nix_rackup,
    nix_rmodbus,
    nix_sinatra,
    nix_uri_1_1_1,
  ),
  impure_host_toolchain=True,
  synopsis='Library for communication with WaterFurnace Aurora control systems',
  home_page='https://github.com/ccutrer/waterfurnace_aurora',
  license='MIT',
)
