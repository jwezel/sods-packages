# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_security = package(
  name='security',
  version='0.1.5',
  source=origin(
    name='security-0.1.5.gem',
    sha256='1drkm2wgjazwzj09db1szrllkag036bdvc3dr42fh1kpr877m5rs',
    url='https://rubygems.org/downloads/security-0.1.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Interact with the macOS Keychain',
  home_page='https://github.com/fastlane-community/security',
  license='MIT',
)
