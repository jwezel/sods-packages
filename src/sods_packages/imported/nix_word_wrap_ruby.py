# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_word_wrap_ruby = package(
  name='word_wrap',
  version='1.0.0',
  source=origin(
    name='word_wrap-1.0.0.gem',
    sha256='1iyc5bc7dbgsd8j3yk1i99ral39f23l6wapi0083fbl19hid8mpm',
    url='https://rubygems.org/downloads/word_wrap-1.0.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='As simple as it gets CLI tool for word-wrapping                           plain-text. You can also use the library in your                           Ruby scripts. Check out the sources for details.',
  home_page='https://github.com/pazdera/word_wrap',
  license='MIT',
)
