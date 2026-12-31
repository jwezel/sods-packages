# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_iostruct import nix_iostruct
from sods_packages.imported.nix_rainbow import nix_rainbow
from sods_packages.imported.nix_ruby import nix_ruby
from sods_packages.imported.nix_zpng import nix_zpng

nix_zsteg = package(
  name='zsteg',
  version='0.2.14',
  source=origin(
    name='zsteg-0.2.14.gem',
    sha256='0vqg35sbicpb93zcwcjyvlqapijh64dfv1v1jh30cqqjhmdf67kn',
    url='https://rubygems.org/downloads/zsteg-0.2.14.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  inputs=(nix_iostruct, nix_zpng, nix_rainbow),
  impure_host_toolchain=True,
  synopsis='Detect stegano-hidden data in PNG & BMP',
  home_page='http://zed.0xff.me/',
  license='MIT',
)
