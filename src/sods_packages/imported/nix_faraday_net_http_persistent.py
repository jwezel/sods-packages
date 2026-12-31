# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_faraday_net_http_persistent = package(
  name='faraday-net_http_persistent',
  version='1.2.0',
  source=origin(
    name='faraday-net_http_persistent-1.2.0.gem',
    sha256='0dc36ih95qw3rlccffcb0vgxjhmipsvxhn6cw71l7ffs0f7vq30b',
    url='https://rubygems.org/downloads/faraday-net_http_persistent-1.2.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Faraday adapter for NetHttpPersistent',
  home_page='https://github.com/lostisland/faraday-net_http_persistent',
  license='MIT',
)
