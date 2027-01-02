# Manual SODS dependency package for the Nix triage target.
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
from sods_packages.imported.nix_hwdata import nix_hwdata
from sods_packages.imported.nix_python3 import nix_python3

# python-hwdata is a single-module setuptools project whose only requirement is
# pointing hwdata.py at the hwdata database.  Install it directly instead of
# bootstrapping setuptools on the host toolchain.
_INSTALL = Shell(
  Text(
    r'''set -eu
hwdata=
while IFS='=' read -r name path; do
  case "$name" in
    hwdata|hwdata-*) hwdata=$path ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$hwdata" ]; then
  echo 'python3-hwdata: missing hwdata input' >&2
  exit 1
fi
python=$(command -v python3 || command -v python)
site="$out/lib/python$("$python" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
hwdata_py=$(find .. -maxdepth 2 -name hwdata.py -print -quit)
if [ -z "$hwdata_py" ]; then
  echo 'python3-hwdata: missing hwdata.py in source tree' >&2
  exit 1
fi
mkdir -p "$site/hwdata-2.4.3.dist-info"
sed "s|/usr/share/hwdata|$hwdata/share/hwdata|g" "$hwdata_py" > "$site/hwdata.py"
printf 'Metadata-Version: 2.1\nName: hwdata\nVersion: 2.4.3\n' \
  > "$site/hwdata-2.4.3.dist-info/METADATA"
: > "$site/hwdata-2.4.3.dist-info/RECORD"'''
  )
)

nix_python_hwdata = package(
  name='python3-hwdata',
  version='2.4.3',
  source=origin(
    name='source',
    sha256='0nqmz4qnjzsiscy45lpan2k0pbvvr75lls1q3lyc7mmg4741vdz5',
    url='https://github.com/xsuchy/python-hwdata/archive/refs/tags/python-hwdata-2.4.3-1.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(GNU_ENVIRONMENT_SCRIPT), _INSTALL)),
  ),
  inputs=(
    nix_hwdata,
    nix_python3,
  ),
  impure_host_toolchain=True,
  synopsis='Python bindings to hwdata',
  home_page='https://github.com/xsuchy/python-hwdata',
  license='GPL-2.0-or-later',
)
