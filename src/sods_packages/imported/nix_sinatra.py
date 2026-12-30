# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_logger_1_7_0 import nix_logger_1_7_0
from sods_packages.imported.nix_mustermann import nix_mustermann
from sods_packages.imported.nix_rack import nix_rack
from sods_packages.imported.nix_rack_protection import nix_rack_protection
from sods_packages.imported.nix_rack_session import nix_rack_session
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_tilt_2_8_0 import nix_tilt_2_8_0

nix_sinatra = package(
  name='sinatra',
  version='4.2.1',
  source=origin(
    name='sinatra-4.2.1.gem',
    sha256='103h6wjpcqp3i034hi44za2v365yz7qk9s5df8lmasq43nqvkbmp',
    url='https://rubygems.org/downloads/sinatra-4.2.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_logger_1_7_0,
    nix_mustermann,
    nix_rack,
    nix_rack_protection,
    nix_rack_session,
    nix_tilt_2_8_0,
  ),
  impure_host_toolchain=True,
  synopsis='Classy web-development dressed in a DSL',
  home_page='http://sinatrarb.com/',
  license='MIT',
)
