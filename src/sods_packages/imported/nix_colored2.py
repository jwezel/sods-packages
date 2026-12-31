# Manually packaged from the upstream RubyGems release.
from __future__ import annotations

from sods.pkgs.buildsystems import ruby_gem_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_ruby import nix_ruby

nix_colored2 = package(
  name='colored2',
  version='3.1.2',
  source=origin(
    name='colored2-3.1.2.gem',
    sha256='0jlbqa9q4mvrm73aw9mxh23ygzbjiqwisl32d8szfb5fxvbjng5i',
    url='https://rubygems.org/downloads/colored2-3.1.2.gem',
  ),
  build_system=ruby_gem_build_system,
  native_inputs=(nix_ruby,),
  impure_host_toolchain=True,
  synopsis='This is a heavily modified fork of http://github.com/defunkt/colored gem, with many sensible pull requests combined. Since the authors of the original gem no longer support it, this might, perhaps, be considered a good alternative.  Simple gem that adds various color methods to String class, and can be used as follows:    require \'colored2\'    puts \'this is red\'.red   puts \'this is red with a yellow background\'.red.on.yellow   puts \'this is red with and italic\'.red.italic   puts \'this is green bold\'.green.bold << \' and regular\'.green   puts \'this is really bold blue on white but reversed\'.bold.blue.on.white.reversed   puts \'this is regular, but \'.red! << \'this is red \'.yellow! << \' and yellow.\'.no_color!   puts (\'this is regular, but \'.red! do     \'this is red \'.yellow! do       \' and yellow.\'.no_color!     end   end)',
  home_page='http://github.com/kigster/colored2',
  license='MIT',
)
