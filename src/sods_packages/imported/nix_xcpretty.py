# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_rouge import nix_rouge
from sods_packages.imported.nix_ruby import nix_ruby

nix_xcpretty = package(
  name='xcpretty',
  version='0.4.1',
  source=origin(
    name='xcpretty-0.4.1.gem',
    sha256='14iqgwrdfzc00b3dc5pal4gm9n7w5hn3wdgmsvirwn7n47km0k5i',
    url='https://rubygems.org/downloads/xcpretty-0.4.1.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_rouge,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='Xcodebuild formatter designed to be piped with `xcodebuild`,     and thus keeping 100% compatibility.      It has modes for CI, running tests (RSpec dot-style),     and it can also mine Bitcoins.',
  home_page='https://github.com/supermarin/xcpretty',
  license='MIT',
)
