# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Click is pure Python.  Install the importable package directly instead of
# pulling in the Nix test/build dependency closure.
_INSTALL = Shell(
  Text(
    r'''set -eu
site="lib/python$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/$site"
cp -a src/click "$out/$site/"
'''
  )
)

nix_click_8_5_1 = package(
  name='click-8.5.1',
  version='8.5.1',
  source=origin(
    name='source',
    sha256='10lgr14r1h9abgwqk66n3rcjb7z2jyb9jx1x15s3byk9rij7svkl',
    url='https://github.com/pallets/click/archive/refs/tags/8.5.1.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_python3_minimal,
  ),
  impure_host_toolchain=True,
  synopsis='Create beautiful command line interfaces in Python',
  home_page='https://click.palletsprojects.com/',
  license='BSD-3-Clause',
)
