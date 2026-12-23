# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

nix_pcre2 = package(
  name='pcre2',
  version='10.49',
  source=origin(
    name='pcre2-10.49.tar.bz2',
    sha256='116k65waxk9zrb52814ifq7di81d2fm5sfb5ivd20sj1pbhmdhak',
    url=(
      'https://github.com/PCRE2Project/pcre2/releases/download/'
      'pcre2-10.49/pcre2-10.49.tar.bz2'
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  impure_host_toolchain=True,
  synopsis='Perl-compatible regular expression library',
  home_page='https://www.pcre.org/',
  license='BSD-3-Clause',
)
