# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    '''mkdir -p "$out/share/amoeba"
cp demo.dat "$out/share/amoeba/"'''
  )
)

nix_amoeba_data = package(
  name='amoeba-data',
  version='1.1',
  source=origin(
    name='amoeba-data_1.1.orig.tar.gz',
    sha256='1bgclr1v63n14bj9nwzm5zxg48nm0cla9bq1rbd5ylxra18k0jbg',
    url='http://http.debian.net/debian/pool/non-free/a/amoeba-data/amoeba-data_1.1.orig.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Fast-paced, polished OpenGL demonstration by Excess (data files)',
  home_page='https://packages.qa.debian.org/a/amoeba-data.html',
  license='LicenseRef-nixos-unfree',
)
