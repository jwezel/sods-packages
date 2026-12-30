# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_websocket_extensions = package(
  name='websocket-extensions',
  version='0.1.5',
  source=origin(
    name='websocket-extensions-0.1.5.gem',
    sha256='0hc2g9qps8lmhibl5baa91b4qx8wqw872rgwagml78ydj8qacsqw',
    url='https://rubygems.org/downloads/websocket-extensions-0.1.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Generic extension manager for WebSocket connections',
  home_page='https://github.com/faye/websocket-extensions-ruby',
  license='Apache-2.0',
)
