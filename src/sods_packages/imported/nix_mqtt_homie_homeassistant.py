# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_homie_mqtt import nix_homie_mqtt
from sods_packages.imported.nix_mqtt_homeassistant import nix_mqtt_homeassistant
from sods_packages.imported.nix_ruby import nix_ruby

nix_mqtt_homie_homeassistant = package(
  name='mqtt-homie-homeassistant',
  version='1.2.2',
  source=origin(
    name='mqtt-homie-homeassistant-1.2.2.gem',
    sha256='1ymni26r7q5drqayq80qq04nh7k8kn6ylypdsk8ysjdlr30pyl2i',
    url='https://rubygems.org/downloads/mqtt-homie-homeassistant-1.2.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_homie_mqtt,
    nix_mqtt_homeassistant,
  ),
  impure_host_toolchain=True,
  synopsis='Library for publishing device auto-discovery configuration for Homie devices',
  home_page='https://github.com/ccutrer/ruby-mqtt-homie-homeassistant',
  license='MIT',
)
