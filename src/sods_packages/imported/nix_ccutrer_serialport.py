# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ffi import nix_ffi
from sods_packages.imported.nix_ruby import nix_ruby

nix_ccutrer_serialport = package(
  name='ccutrer-serialport',
  version='1.2.0',
  source=origin(
    name='ccutrer-serialport-1.2.0.gem',
    sha256='069fzwdij5i6iiqzfjb75bhkz7nwnqrwsr4m1m8ak149pcvjwm08',
    url='https://rubygems.org/downloads/ccutrer-serialport-1.2.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_ffi,
  ),
  impure_host_toolchain=True,
  synopsis='Linux/OS X RS-232 serial port communication',
  home_page='https://github.com/ccutrer/ccutrer-serialport',
  license='MIT',
)
