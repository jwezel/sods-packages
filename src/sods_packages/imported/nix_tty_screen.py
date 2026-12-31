# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_tty_screen = package(
  name='tty-screen',
  version='0.8.2',
  source=origin(
    name='tty-screen-0.8.2.gem',
    sha256='0l4vh6g333jxm9lakilkva2gn17j6gb052626r1pdbmy2lhnb460',
    url='https://rubygems.org/downloads/tty-screen-0.8.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Terminal screen size detection that works on Linux, macOS and Windows systems and supports Ruby MRI, JRuby, TruffleRuby and Rubinius interpreters.',
  home_page='https://ttytoolkit.org',
  license='MIT',
)
