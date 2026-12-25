# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_click_8_5_1 import nix_click_8_5_1
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

_INSTALL = Shell(
  Text(
    r'''set -eu
site="lib/python$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/$site"
cp -a click_log "$out/$site/"
'''
  )
)

nix_click_log = package(
  name='click-log',
  version='0.4.0',
  source=origin(
    name='click-log-0.4.0.tar.gz',
    sha256='0xdr4ff1m9ai24yqr7zjgl2nrvrybsmxicydgcir2i6519bzhw1r',
    url='https://files.pythonhosted.org/packages/source/c/click-log/click-log-0.4.0.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_click_8_5_1,
    nix_python3_minimal,
  ),
  impure_host_toolchain=True,
  synopsis='Logging integration for Click',
  home_page='https://github.com/click-contrib/click-log/',
  license='MIT',
)
