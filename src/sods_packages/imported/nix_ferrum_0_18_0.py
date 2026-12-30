# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_addressable import nix_addressable
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_websocket_driver import nix_websocket_driver

nix_ferrum_0_18_0 = package(
  name='ferrum-0.18.0',
  version='0.18.0',
  source=origin(
    name='ferrum-0.18.0.gem',
    sha256='1inpi750jjbjlhqcf414jfx966zc6i5j3sc7y1sivz2jwcbbxf2c',
    url='https://rubygems.org/downloads/ferrum-0.18.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_addressable,
    nix_base64_0_3_0,
    nix_concurrent_ruby,
    nix_ruby,
    nix_websocket_driver,
  ),
  impure_host_toolchain=True,
  synopsis='Headless Chrome/Chromium driver for Ruby',
  home_page='https://github.com/rubycdp/ferrum',
  license='MIT',
)
