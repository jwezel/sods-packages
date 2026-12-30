# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_net_telnet = package(
  name='net-telnet',
  version='0.2.0',
  source=origin(
    name='net-telnet-0.2.0.gem',
    sha256='16nkxc79nqm7fd6w1fba4kb98vpgwnyfnlwxarpdcgywz300fc15',
    url='https://rubygems.org/downloads/net-telnet-0.2.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Provides telnet client functionality.',
  home_page='https://github.com/ruby/net-telnet',
  license='ruby',
)
