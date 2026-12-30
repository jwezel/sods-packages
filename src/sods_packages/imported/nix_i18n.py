# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_concurrent_ruby import nix_concurrent_ruby
from sods_packages.imported.nix_ruby import nix_ruby

nix_i18n = package(
  name='i18n',
  version='1.14.5',
  source=origin(
    name='i18n-1.14.5.gem',
    sha256='1ffix518y7976qih9k1lgnc17i3v6yrlh0a3mckpxdb4wc2vrp16',
    url='https://rubygems.org/downloads/i18n-1.14.5.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(
    nix_concurrent_ruby,
    nix_ruby,
  ),
  impure_host_toolchain=True,
  synopsis='New wave Internationalization support for Ruby',
  home_page='https://github.com/ruby-i18n/i18n',
  license='MIT',
)
