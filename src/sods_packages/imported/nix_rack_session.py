# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_base64_0_3_0 import nix_base64_0_3_0
from sods_packages.imported.nix_rack import nix_rack
from sods_packages.imported.nix_ruby import nix_ruby

nix_rack_session = package(
  name='rack-session',
  version='2.1.2',
  source=origin(
    name='rack-session-2.1.2.gem',
    sha256='1s7zcxlmg88a6dam4aqbgk9xkpy6dkdfqmmcszkkliy3q3w38m2r',
    url='https://rubygems.org/downloads/rack-session-2.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_base64_0_3_0,
    nix_rack,
  ),
  impure_host_toolchain=True,
  synopsis='A session implementation for Rack.',
  home_page='https://github.com/rack/rack-session',
  license='MIT',
)
