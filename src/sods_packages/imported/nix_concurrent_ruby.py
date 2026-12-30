# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell
from sods_packages.imported.nix_ruby import nix_ruby

# The gem's gemspec sets require_paths to ``lib/concurrent-ruby``.
_INSTALL_LIB = Shell(
  Text('cp -a lib/concurrent-ruby/. "$out/lib/ruby/site_ruby/"')
)

nix_concurrent_ruby = package(
  name='concurrent-ruby',
  version='1.3.4',
  source=origin(
    name='concurrent-ruby-1.3.4.gem',
    sha256='0chwfdq2a6kbj6xz9l6zrdfnyghnh32si82la1dnpa5h75ir5anl',
    url='https://rubygems.org/downloads/concurrent-ruby-1.3.4.gem',
  ),
  build_system=ruby_gem_build_system,
  phases=ruby_gem_build_system.phases.after(
    'install', Phase('install-concurrent-ruby', (_INSTALL_LIB,))
  ),
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Modern concurrency tools for Ruby',
  home_page='http://www.concurrent-ruby.com',
  license='MIT',
)
