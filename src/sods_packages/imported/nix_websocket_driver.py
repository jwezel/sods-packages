# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_websocket_extensions import nix_websocket_extensions

nix_websocket_driver = package(
  name='websocket-driver',
  version='0.8.2',
  source=origin(
    name='websocket-driver-0.8.2.gem',
    sha256='0ij19k6034x0c4hw0ywa7wnk5s912r8aq0hhjss10d5z36q5dicp',
    url='https://rubygems.org/downloads/websocket-driver-0.8.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_base64_0_3_0,
    nix_ruby,
    nix_websocket_extensions,
  ),
  impure_host_toolchain=True,
  synopsis='WebSocket protocol handler with pluggable I/O',
  home_page='https://github.com/faye/websocket-driver-ruby',
  license='Apache-2.0',
)
