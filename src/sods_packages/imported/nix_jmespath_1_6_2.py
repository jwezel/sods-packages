# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_jmespath_1_6_2 = package(
  name='jmespath-1.6.2',
  version='1.6.2',
  source=origin(
    name='jmespath-1.6.2.gem',
    sha256='1cdw9vw2qly7q7r41s7phnac264rbsdqgj4l0h4nqgbjb157g393',
    url='https://rubygems.org/downloads/jmespath-1.6.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Implements JMESPath for Ruby',
  home_page='http://github.com/trevorrowe/jmespath.rb',
  license='Apache-2.0',
)
