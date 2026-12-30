# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_net_telnet import nix_net_telnet
from sods_packages.imported.nix_ruby import nix_ruby

nix_net_telnet_rfc2217 = package(
  name='net-telnet-rfc2217',
  version='1.0.2',
  source=origin(
    name='net-telnet-rfc2217-1.0.2.gem',
    sha256='0k7wvzar002333gqrprr71cm1xrpi9y578jvwfnsr47ka07w1f7f',
    url='https://rubygems.org/downloads/net-telnet-rfc2217-1.0.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_net_telnet,
  ),
  impure_host_toolchain=True,
  synopsis='Library for getting an IO-like object for a remote serial port',
  home_page='https://github.com/ccutrer/net-telnet-2217',
  license='MIT',
)
