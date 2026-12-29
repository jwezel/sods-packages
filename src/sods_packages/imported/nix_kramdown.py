# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_kramdown = package(
  name='kramdown',
  version='2.4.0',
  source=origin(
    name='kramdown-2.4.0.gem',
    sha256='1ic14hdcqxn821dvzki99zhmcy130yhv5fqfffkcf87asv5mnbmn',
    url='https://rubygems.org/downloads/kramdown-2.4.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Fast, pure-Ruby Markdown-superset converter',
  home_page='https://kramdown.gettalong.org',
  license='MIT',
)
