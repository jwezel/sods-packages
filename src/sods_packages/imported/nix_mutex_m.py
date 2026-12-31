# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_mutex_m = package(
  name='mutex_m',
  version='0.3.0',
  source=origin(
    name='mutex_m-0.3.0.gem',
    sha256='0l875dw0lk7b2ywa54l0wjcggs94vb7gs8khfw9li75n2sn09jyg',
    url='https://rubygems.org/downloads/mutex_m-0.3.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='Mixin to extend objects to be handled like a Mutex.',
  home_page='https://github.com/ruby/mutex_m',
  license='Ruby OR BSD-2-Clause',
)
