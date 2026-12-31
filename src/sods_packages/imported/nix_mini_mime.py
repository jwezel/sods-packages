# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mini_mime = package(
  name='mini_mime',
  version='1.1.5',
  source=origin(
    name='mini_mime-1.1.5.gem',
    sha256='1vycif7pjzkr29mfk4dlqv3disc5dn0va04lkwajlpr1wkibg0c6',
    url='https://rubygems.org/downloads/mini_mime-1.1.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='A minimal mime type library',
  home_page='https://github.com/discourse/mini_mime',
  license='MIT',
)
