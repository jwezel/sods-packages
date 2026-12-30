# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds update-python-libraries with runCommand, copying the
# Nixpkgs-local Python helper into the output and substituting the runtime
# tools.  Fetch that script from the pinned Nixpkgs revision since it has no
# separate upstream release archive.
_NIXPKGS_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_NIXPKGS_RAW = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  f'{_NIXPKGS_REV}/pkgs/by-name/up/update-python-libraries/'
  'update-python-libraries.py'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
install -m755 "$src" "$out/bin/update-python-libraries"'''
  )
)

nix_update_python_libraries = package(
  name='update-python-libraries',
  version='0',
  source=origin(
    name='update-python-libraries.py',
    sha256='415a1b362c44226e97b0e6f6c038be25bd40a65272eeb557361e22237a211710',
    url=_NIXPKGS_RAW,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Update a Python package expression by passing in the .nix file',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
