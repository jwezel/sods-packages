# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_CFPropertyList import nix_CFPropertyList
from sods_packages.imported.nix_atomos import nix_atomos
from sods_packages.imported.nix_claide import nix_claide
from sods_packages.imported.nix_colored2 import nix_colored2
from sods_packages.imported.nix_nanaimo import nix_nanaimo
from sods_packages.imported.nix_rexml import nix_rexml
from sods_packages.imported.nix_ruby import nix_ruby

nix_xcodeproj = package(
  name='xcodeproj',
  version='1.27.0',
  source=origin(
    name='xcodeproj-1.27.0.gem',
    sha256='1lslz1kfb8jnd1ilgg02qx0p0y6yiq8wwk84mgg2ghh58lxsgiwc',
    url='https://rubygems.org/downloads/xcodeproj-1.27.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_CFPropertyList,
    nix_atomos,
    nix_claide,
    nix_colored2,
    nix_nanaimo,
    nix_rexml,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Xcodeproj lets you create and modify Xcode projects from Ruby. Script boring management tasks or build Xcode-friendly libraries. Also includes support for Xcode workspaces (.xcworkspace) and configuration files (.xcconfig).',
  home_page='https://github.com/fastlane/xcodeproj',
  license='MIT',
)
