# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Joblib's core is pure Python; lz4, psutil and threadpoolctl are optional
# runtime accelerators and are not needed to import or use the bundled stack.
_INSTALL = Shell(
  Text(
    r'''set -eu
site="lib/python$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/$site"
cp -a joblib "$out/$site/"
'''
  )
)

nix_joblib = package(
  name='joblib',
  version='1.5.3',
  source=origin(
    name='joblib-1.5.3.tar.gz',
    sha256='18wdd19mkkmr7znslcqycgkyjyvkpf26s3gxcdl100b8kqka6qc5',
    url='https://files.pythonhosted.org/packages/source/j/joblib/joblib-1.5.3.tar.gz',
    urls=('https://pypi.io/packages/source/j/joblib/joblib-1.5.3.tar.gz',),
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
  synopsis='Lightweight pipelining: using Python functions as pipeline jobs',
  home_page='https://joblib.readthedocs.io/',
  license='BSD-3-Clause',
)
