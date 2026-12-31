# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_iostruct import nix_iostruct
from sods_packages.imported.nix_rainbow import nix_rainbow
from sods_packages.imported.nix_ruby import nix_ruby

nix_zpng = package(
  name='zpng',
  version='0.4.6',
  source=origin(
    name='zpng-0.4.6.gem',
    sha256='0vi4chg2k17ha6ax6wg2fa7bri0c85xzxkd55xk68j5cgngn5x20',
    url='https://rubygems.org/downloads/zpng-0.4.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  inputs=(nix_iostruct, nix_rainbow),
  impure_host_toolchain=True,
  synopsis='Pure ruby PNG file manipulation & validation',
  home_page='http://github.com/zed-0xff/zpng',
  license='MIT',
)
