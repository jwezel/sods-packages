# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_claide import nix_claide
from sods_packages.imported.nix_fastlane import nix_fastlane
from sods_packages.imported.nix_ruby import nix_ruby

nix_xcode_install = package(
  name='xcode-install',
  version='2.8.1',
  source=origin(
    name='xcode-install-2.8.1.gem',
    sha256='11mkjyz5icxyskmchwh1vld9vdlhc794356nbla88dgjaqhjddvl',
    url='https://rubygems.org/downloads/xcode-install-2.8.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_claide,
    nix_fastlane,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Install and update your Xcodes automatically',
  home_page='https://github.com/xcpretty/xcode-install',
  license='MIT',
)
