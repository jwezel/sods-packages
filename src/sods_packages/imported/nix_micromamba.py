# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs recipe has no source of its own: it copies the ``mamba`` binary
# built by ``mamba-cpp`` under the name ``micromamba``.  Upstream publishes the
# equivalent standalone ``micromamba`` binary as a conda package on
# micro.mamba.pm; extract that binary instead of rebuilding the entire mamba
# C++ dependency closure (libmamba, libsolv, rpm, systemd, ...).
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
tar xjf "$src" -O bin/micromamba > "$out/bin/micromamba"
chmod 755 "$out/bin/micromamba"'''
  )
)

nix_micromamba = package(
  name='micromamba',
  version='2.9.0',
  source=origin(
    name='micromamba-2.9.0-linux-64.tar.bz2',
    sha256='1pa063qkp6km5xp76gqkg4d0f3gr7sm5290aksyn6qvy2a1c6qc7',
    url='https://micro.mamba.pm/api/micromamba/linux-64/2.9.0',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Reimplementation of the conda package manager',
  home_page='https://github.com/mamba-org/mamba',
  license='BSD-3-Clause',
)
