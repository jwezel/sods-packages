# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_nkf_0_2_0 import nix_nkf_0_2_0
from sods_packages.imported.nix_rexml import nix_rexml
from sods_packages.imported.nix_ruby import nix_ruby

nix_CFPropertyList = package(
  name='CFPropertyList',
  version='3.0.7',
  source=origin(
    name='CFPropertyList-3.0.7.gem',
    sha256='0k1w5i4lb1z941m7ds858nly33f3iv12wvr1zav5x3fa99hj2my4',
    url='https://rubygems.org/downloads/CFPropertyList-3.0.7.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_base64_0_3_0,
    nix_nkf_0_2_0,
    nix_rexml,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='This is a module to read, write and manipulate both binary and XML property lists as defined by apple.',
  home_page='https://github.com/ckruse/CFPropertyList',
  license='MIT',
)
