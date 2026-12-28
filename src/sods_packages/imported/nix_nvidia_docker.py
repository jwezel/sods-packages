# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import copy_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs's nvidia-docker is a symlinkJoin wrapper; the nvidia-docker-unwrapped
# recipe installs the wrapper script with a custom build/install phase instead
# of running make.  Reproduce that phase directly from the unpacked checkout.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/bin"\n'
    'cp "$src/nvidia-docker" "$out/bin/nvidia-docker"\n'
    'sed -i "s/@VERSION@/2.5.0/g" "$out/bin/nvidia-docker"\n'
    'chmod +x "$out/bin/nvidia-docker"'
  )
)

nix_nvidia_docker = package(
  name='nvidia-docker',
  version='2.5.0',
  source=origin(
    name='nvidia-docker-2.5.0',
    sha256='1n1k7fnimky67s12p2ycaq9mgk245fchq62vgd7bl3bzfcbg0z4h',
    url='https://github.com/NVIDIA/nvidia-docker/archive/v2.5.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=copy_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='NVIDIA container runtime for Docker',
  home_page='https://github.com/NVIDIA/nvidia-docker',
  license='BSD-3-Clause',
)
