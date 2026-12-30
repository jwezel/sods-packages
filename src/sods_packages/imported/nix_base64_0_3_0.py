# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_base64_0_3_0 = package(
  name='base64-0.3.0',
  version='0.3.0',
  source=origin(
    name='base64-0.3.0.gem',
    sha256='0yx9yn47a8lkfcjmigk79fykxvr80r4m1i35q82sxzynpbm7lcr7',
    url='https://rubygems.org/downloads/base64-0.3.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Support for encoding and decoding binary data using a Base64 representation.',
  home_page='https://github.com/ruby/base64',
  license='Ruby BSD-2-Clause',
)
