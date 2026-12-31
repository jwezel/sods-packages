# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_optparse = package(
  name='optparse',
  version='0.6.0',
  source=origin(
    name='optparse-0.6.0.gem',
    sha256='1306kdvq0xr333xma4452zvvvw6mx7fw20fwi6508i6dq5lh9s95',
    url='https://rubygems.org/downloads/optparse-0.6.0.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='OptionParser is a class for command-line option analysis.  It is much more advanced, yet also easier to use, than GetoptLong, and is a more Ruby-oriented solution.',
  home_page='https://github.com/ruby/optparse',
  license='Ruby OR BSD-2-Clause',
)
