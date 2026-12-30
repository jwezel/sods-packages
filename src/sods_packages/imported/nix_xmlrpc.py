# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_rexml import nix_rexml
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_webrick import nix_webrick

nix_xmlrpc = package(
  name='xmlrpc',
  version='0.3.4',
  source=origin(
    name='xmlrpc-0.3.4.gem',
    sha256='0hjlvq952c80khrj084a3csawrwlshd1v3n8abv5hbpqry6y18jk',
    url='https://rubygems.org/downloads/xmlrpc-0.3.4.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_rexml,
    nix_ruby,
    nix_webrick,
  ),
  impure_host_toolchain=True,
  synopsis='XMLRPC is a lightweight protocol',
  home_page='https://github.com/ruby/xmlrpc',
  license='Ruby',
)
