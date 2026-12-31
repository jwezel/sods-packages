# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_sysrandom import nix_sysrandom

nix_fastlane_sirp = package(
  name='fastlane-sirp',
  version='1.0.0',
  source=origin(
    name='fastlane-sirp-1.0.0.gem',
    sha256='0hg6ql3g25f96fsmwr9xlxpn8afa7wvjampnrh1fqffhphjqyiv6',
    url='https://rubygems.org/downloads/fastlane-sirp-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_sysrandom,
  ),
  impure_host_toolchain=True,
  synopsis='A Ruby implementation of the Secure Remote Password protocol (SRP-6a).     SiRP is a cryptographically strong authentication protocol for     password-based, mutual authentication over an insecure network connection.',
  home_page='https://github.com/grempe/sirp',
  license='BSD-3-Clause',
)
