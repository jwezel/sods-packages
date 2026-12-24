# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  GNU_ENVIRONMENT_SCRIPT,
  UNPACK_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_libxcrypt import nix_libxcrypt

nix_perl = package(
  name='perl',
  version='5.42.3',
  source=origin(
    name='perl-5.42.3.tar.gz',
    sha256='09rnhbqb9s24q5pysbwi5wsv9p3r4a9spkzh2pgmqyw3hl4p8dqi',
    url='https://cpan.metacpan.org/src/5.0/perl-5.42.3.tar.gz',
    urls=(
      'https://cpan.perl.org/src/5.0/perl-5.42.3.tar.gz',
      'https://mirrors.kernel.org/CPAN/src/5.0/perl-5.42.3.tar.gz',
      'https://backpan.perl.org/src/5.0/perl-5.42.3.tar.gz',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase(
      'configure',
      (
        Shell(GNU_ENVIRONMENT_SCRIPT),
        Shell(
          Text(
            './Configure -des \\\n'
            '  -Dprefix="$out" \\\n'
            '  -Dinstallstyle=lib/perl5 \\\n'
            '  -Uinstallusrbinperl \\\n'
            '  -Dcc=cc \\\n'
            '  -Duseshrplib'
          )
        ),
      ),
    ),
    Phase('build', (Shell(Text('make -j"${SODS_JOBS:-1}"')),)),
    Phase('install', (Shell(Text('make install')),)),
  ),
  outputs=('out', 'man', 'devdoc'),
  inputs=(
    nix_libxcrypt,
  ),
  impure_host_toolchain=True,
  synopsis='Standard implementation of the Perl 5 programming language',
  home_page='https://www.perl.org/',
  license='Artistic-1.0',
)
