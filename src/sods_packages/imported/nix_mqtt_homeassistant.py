# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_json_2_21_1 import nix_json_2_21_1
from sods_packages.imported.nix_mqtt_ccutrer import nix_mqtt_ccutrer
from sods_packages.imported.nix_ruby import nix_ruby

nix_mqtt_homeassistant = package(
  name='mqtt-homeassistant',
  version='1.2.1',
  source=origin(
    name='mqtt-homeassistant-1.2.1.gem',
    sha256='07g17lnxk06khfnfdnw221s9rqldgbcvbw82yd2310z71lsblnha',
    url='https://rubygems.org/downloads/mqtt-homeassistant-1.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_json_2_21_1,
    nix_mqtt_ccutrer,
  ),
  impure_host_toolchain=True,
  synopsis='Library for publishing device auto-discovery configuration for Home Assistant',
  home_page='https://github.com/ccutrer/ruby-mqtt-homeassistant',
  license='MIT',
)
