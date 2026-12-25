# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_click_8_5_1 import nix_click_8_5_1
from sods_packages.imported.nix_click_log import nix_click_log
from sods_packages.imported.nix_depot_tools import nix_depot_tools
from sods_packages.imported.nix_joblib import nix_joblib
from sods_packages.imported.nix_nurl import nix_nurl
from sods_packages.imported.nix_openssl_gclient import nix_openssl_gclient
from sods_packages.imported.nix_platformdirs import nix_platformdirs
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Nixpkgs' gclient2nix is a runCommand around a local Python script.  Fetch the
# script from the pinned Nixpkgs revision, point it at the depot_tools checkout,
# and wrap the interpreter path and pure-Python dependencies explicitly.
_INSTALL = Shell(
  Text(
    r'''set -eu
python_min=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^python3-minimal=//p')
click=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^click-8.5.1=//p')
click_log=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^click-log=//p')
joblib=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^joblib=//p')
platformdirs=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^platformdirs=//p')
depot_tools=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^depot-tools=//p')
nurl=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^nurl=//p')
openssl=$(printf '%s\n' "$SODS_INPUTS" | sed -n 's/^openssl-gclient=//p')
for value in "$python_min" "$click" "$click_log" "$joblib" "$platformdirs" "$depot_tools" "$nurl" "$openssl"; do
  if [ -z "$value" ]; then
    echo "gclient2nix: missing input path" >&2
    exit 1
  fi
done
site="lib/python$("$python_min/bin/python3" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/bin" "$out/libexec"
sed "s|@depot_tools_checkout@|$depot_tools|g" "$src" > "$out/libexec/gclient2nix.py"
chmod 644 "$out/libexec/gclient2nix.py"
cat > "$out/bin/gclient2nix" <<EOF
#!/bin/sh
export PYTHONPATH='$click/$site:$click_log/$site:$joblib/$site:$platformdirs/$site'
export LD_LIBRARY_PATH='$openssl/lib':"\$LD_LIBRARY_PATH"
export PATH='$nurl/bin':"\$PATH"
exec '$python_min/bin/python3' '$out/libexec/gclient2nix.py' "\$@"
EOF
chmod 755 "$out/bin/gclient2nix"
"$out/bin/gclient2nix" --help >/dev/null
'''
  )
)

nix_gclient2nix = package(
  name='gclient2nix',
  version='0',
  source=origin(
    name='gclient2nix.py',
    sha256='0wrx5rh5yzhipi0nprzgkd2zwaqxgli2kvnyhg3xpd4fmf8wfbpx',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/gc/gclient2nix/gclient2nix.py'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(
    nix_python3_minimal,
    nix_click_8_5_1,
    nix_click_log,
    nix_joblib,
    nix_platformdirs,
    nix_depot_tools,
    nix_nurl,
    nix_openssl_gclient,
  ),
  impure_host_toolchain=True,
  synopsis='Generate Nix fetcher descriptions for gclient dependency trees',
  home_page='https://github.com/NixOS/nixpkgs/tree/master/pkgs/by-name/gc/gclient2nix',
  license='',
)
