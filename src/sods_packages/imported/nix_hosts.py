# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_linebreak import nix_linebreak
from sods_packages.imported.nix_ruby import nix_ruby

nix_hosts = package(
  name='hosts',
  version='0.1.1',
  source=origin(
    name='hosts-0.1.1.gem',
    sha256='0s1mbn73ig5dy69dr8461574kq1ig6rdz89r1w5f8i7gvx9g9z9v',
    url='https://rubygems.org/downloads/hosts-0.1.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_linebreak,
  ),
  impure_host_toolchain=True,
  synopsis='Host file manipulation for Ruby',
  home_page='http://github.com/aef/hosts',
  license='ISC',
)
