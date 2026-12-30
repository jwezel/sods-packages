# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_rack import nix_rack
from sods_packages.imported.nix_ruby import nix_ruby

nix_rack_protection = package(
  name='rack-protection',
  version='4.2.1',
  source=origin(
    name='rack-protection-4.2.1.gem',
    sha256='1b4bamcbpk29i7jvly3i7ayfj69yc1g03gm4s7jgamccvx12hvng',
    url='https://rubygems.org/downloads/rack-protection-4.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_base64_0_3_0,
    nix_logger_1_7_0,
    nix_rack,
  ),
  impure_host_toolchain=True,
  synopsis='Protect against typical web attacks, works with all Rack apps, including',
  home_page='https://sinatrarb.com/protection/',
  license='MIT',
)
