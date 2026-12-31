# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_colored_1_2 = package(
  name='colored-1.2',
  version='1.2',
  source=origin(
    name='colored-1.2.gem',
    sha256='0b0x5jmsyi0z69bm6sij1k89z7h0laag3cb4mdn7zkl9qmxb90lx',
    url='https://rubygems.org/downloads/colored-1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='>> puts "this is red".red     >> puts "this is red with a blue background (read: ugly)".red_on_blue    >> puts "this is red with an underline".red.underline    >> puts "this is really bold and really blue".bold.blue    >> logger.debug "hey this is broken!".red_on_yellow     # in rails    >> puts Color.red "This is red" # but this part is mostly untested',
  home_page='http://github.com/defunkt/colored',
  license='Ruby',
)
