# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_multi_json = package(
  name='multi_json',
  version='1.15.0',
  source=origin(
    name='multi_json-1.15.0.gem',
    sha256='0pb1g1y3dsiahavspyzkdy39j4q377009f6ix0bh1ag4nqw43l0z',
    url='https://rubygems.org/downloads/multi_json-1.15.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A common interface to multiple JSON libraries, including fast_jsonparser, Oj, Yajl, and the JSON gem.',
  home_page='https://github.com/sferik/multi_json',
  license='MIT',
)
