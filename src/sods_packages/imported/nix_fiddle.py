# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_fiddle = package(
  name='fiddle',
  version='1.1.8',
  source=origin(
    name='fiddle-1.1.8.gem',
    sha256='1vifygrkw22gcd4wzh8gc4pv6h1zpk6kll6mmprrf5174wvfxa3z',
    url='https://rubygems.org/downloads/fiddle-1.1.8.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A libffi wrapper for Ruby',
  home_page='https://github.com/ruby/fiddle',
  license='Ruby',
)
