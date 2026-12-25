# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Platformdirs is pure Python and has no runtime dependencies.
_INSTALL = Shell(
  Text(
    r'''set -eu
site="lib/python$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/$site"
cp -a src/platformdirs "$out/$site/"
cat > "$out/$site/platformdirs/version.py" <<'PY'
__version__ = '4.11.3'
__version_tuple__ = (4, 11, 3)
PY
'''
  )
)

nix_platformdirs = package(
  name='platformdirs',
  version='4.11.3',
  source=origin(
    name='source',
    sha256='0cnwvrdpkqisqzs2s94x9z0xadwvxp0q4vb2ngcaq19dmskh9psg',
    url='https://github.com/tox-dev/platformdirs/archive/refs/tags/4.11.3.tar.gz',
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
  synopsis='Module for determining appropriate platform-specific directories',
  home_page='https://platformdirs.readthedocs.io/',
  license='MIT',
)
