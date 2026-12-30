# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_uri_1_1_1 import nix_uri_1_1_1

nix_mqtt_ccutrer = package(
  name='mqtt-ccutrer',
  version='1.1.2',
  source=origin(
    name='mqtt-ccutrer-1.1.2.gem',
    sha256='0n24dk6v4s0593v4dkpig4s60qixjlpiyl2a3j3kmj27yrsvvs6v',
    url='https://rubygems.org/downloads/mqtt-ccutrer-1.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_logger_1_7_0,
    nix_uri_1_1_1,
  ),
  impure_host_toolchain=True,
  synopsis='Implementation of the MQTT protocol',
  home_page='https://github.com/ccutrer/ruby-mqtt',
  license='MIT',
)
