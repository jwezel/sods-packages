# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_emoji_regex = package(
  name='emoji_regex',
  version='3.2.3',
  source=origin(
    name='emoji_regex-3.2.3.gem',
    sha256='0jsnrkfy345v66jlm2xrz8znivfnamg3mfzkddn414bndf2vxn7c',
    url='https://rubygems.org/downloads/emoji_regex-3.2.3.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A set of Ruby regular expressions for matching Unicode Emoji symbols.',
  home_page='https://github.com/ticky/ruby-emoji-regex',
  license='MIT',
)
