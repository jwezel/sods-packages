# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_python3_minimal import nix_python3_minimal

# Nixpkgs builds ttnn-visualizer as a Python package whose frontend is compiled
# with pnpm and wraps both in a writeShellScriptBin.  The recipe exposes no
# source attribute (the fetchFromGitHub lives in a let binding inside the
# by-name recipe), and upstream publishes a wheel for the same release with the
# compiled frontend static assets already included, so install that artifact
# and provide the launcher script directly.
_INSTALL = Shell(
  Text(
    r'''set -eu
python_min=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^python3-minimal=//p' | head -n 1)
if [ -z "$python_min" ] || [ ! -x "$python_min/bin/python3" ]; then
  echo "ttnn-visualizer: missing python3-minimal input" >&2
  exit 1
fi
site="lib/python$("$python_min/bin/python3" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"
mkdir -p "$out/$site" "$out/bin"
python3 -m zipfile -e "$src" "$out/$site"
cat > "$out/bin/ttnn-visualizer" <<EOF
#!$python_min/bin/python3
import os
import sys

sys.path.insert(0, '$out/$site')
os.environ.setdefault('FLASK_ENV', 'production')

from ttnn_visualizer.app import main

if __name__ == '__main__':
  sys.exit(main())
EOF
chmod 755 "$out/bin/ttnn-visualizer"
'''
  )
)

nix_ttnn_visualizer = package(
  name='ttnn-visualizer',
  version='0.110.0',
  source=origin(
    name='ttnn_visualizer-0.110.0-py3-none-any.whl',
    sha256='1xa32xlzc9ly6mznqldb9zggrl3xyqyk2k0wd9x6cd2xbi4gb40l',
    url=(
      'https://files.pythonhosted.org/packages/38/4a/'
      'c747a2227bf1ea4888d040cda29cd1e7af7e6eabe094e0687b2abb786c67/'
      'ttnn_visualizer-0.110.0-py3-none-any.whl'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(nix_python3_minimal,),
  impure_host_toolchain=True,
  synopsis='Tool for visualizing and analyzing TT-NN model execution',
  home_page='https://github.com/tenstorrent/ttnn-visualizer',
  license='Apache-2.0',
)
