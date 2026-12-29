# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_clipboard = package(
  name='clipboard',
  version='1.0.6',
  source=origin(
    name='clipboard-1.0.6.gem',
    sha256='11r5xi1fhll4qxna2sg83vmnphjzqc4pzwdnmc5qwvdps5jbz7cq',
    url='https://rubygems.org/downloads/clipboard-1.0.6.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Easy access to the clipboard on Linux, MacOS and Windows.',
  home_page='http://github.com/janlelis/clipboard',
  license='MIT',
)
