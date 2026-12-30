# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_mqtt_ccutrer import nix_mqtt_ccutrer
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_ruby2_keywords import nix_ruby2_keywords

nix_homie_mqtt = package(
  name='homie-mqtt',
  version='1.8.2',
  source=origin(
    name='homie-mqtt-1.8.2.gem',
    sha256='0vvvig5ccbj7byhn038s9d0w7vs3h3s0n4rrs60vq66n2nra2hnj',
    url='https://rubygems.org/downloads/homie-mqtt-1.8.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_mqtt_ccutrer,
    nix_ruby2_keywords,
  ),
  impure_host_toolchain=True,
  synopsis='Library for publishing devices that conform to the Homie spec.',
  home_page='https://github.com/ccutrer/homie-mqtt',
  license='MIT',
)
