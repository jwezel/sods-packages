# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_terraspace = package(
  name='terraspace',
  version='2.2.17',
  source=origin(
    name='terraspace-2.2.17.gem',
    sha256='1zmnp71fwcj453cafmb8iicbk93flk98wh0wdk0q9xd3mgm3qh6x',
    url='https://rubygems.org/downloads/terraspace-2.2.17.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Terraform framework that provides an organized structure, and keeps your code DRY',
  home_page='https://github.com/boltops-tools/terraspace',
  license='Apache-2.0',
)
