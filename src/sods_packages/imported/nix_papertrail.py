# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ansi import nix_ansi
from sods_packages.imported.nix_chronic import nix_chronic
from sods_packages.imported.nix_ruby import nix_ruby

nix_papertrail = package(
  name='papertrail',
  version='0.11.2',
  source=origin(
    name='papertrail-0.11.2.gem',
    sha256='170zhgahrgpwj4cb9xj8104yqcf9gva8qk5vqpmw3g8rq29jxshy',
    url='https://rubygems.org/downloads/papertrail-0.11.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_ruby,
    nix_chronic,
    nix_ansi,
  ),
  impure_host_toolchain=True,
  synopsis='Command-line client for Papertrail hosted log management service.',
  home_page='http://github.com/papertrail/papertrail-cli',
  license='MIT',
)
