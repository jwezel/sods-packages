# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_aws_eventstream = package(
  name='aws-eventstream',
  version='1.3.2',
  source=origin(
    name='aws-eventstream-1.3.2.gem',
    sha256='1mvjjn8vh1c3nhibmjj9qcwxagj6m9yy961wblfqdmvhr9aklb3y',
    url='https://rubygems.org/downloads/aws-eventstream-1.3.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Amazon Web Services event stream library. Decodes and encodes binary stream under `vnd.amazon.event-stream` content-type',
  home_page='https://github.com/aws/aws-sdk-ruby',
  license='Apache-2.0',
)
