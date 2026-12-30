# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_sequel = package(
  name='sequel',
  version='5.90.0',
  source=origin(
    name='sequel-5.90.0.gem',
    sha256='1s5qhylirrmfbjhdjdfqaiksjlaqmgixl25sxd8znq8dqwqlrydz',
    url='https://rubygems.org/downloads/sequel-5.90.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='The Database Toolkit for Ruby',
  home_page='https://sequel.jeremyevans.net',
  license='MIT',
)
