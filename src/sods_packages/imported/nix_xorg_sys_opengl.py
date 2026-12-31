# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_expat import nix_expat
from sods_packages.imported.nix_libdrm import nix_libdrm
from sods_packages.imported.nix_libxext import nix_libxext
from sods_packages.imported.nix_libxxf86vm import nix_libxxf86vm

# Nixpkgs' xorg-sys-opengl has no upstream release: its recipe is an impure
# wrapper whose in-tree builder.sh links host /usr/lib OpenGL libraries and a
# few Nix libraries into $out/lib.  Fetch the pinned builder script and run it
# with the same neededLibs (minus the compiler library chain).
_INSTALL = Shell(
  Text(
    r'''set -eu
neededLibs=
while IFS='=' read -r name path; do
  case "$name" in
    libxxf86vm|libxext|expat|libdrm)
      neededLibs="$neededLibs $path"
      ;;
  esac
done <<EOF
${SODS_INPUTS:-}
EOF
export neededLibs
bash "$src"'''
  )
)

nix_xorg_sys_opengl = package(
  name='xorg-sys-opengl',
  version='3',
  source=origin(
    name='builder.sh',
    sha256='sha256-aGvmBCGe45hE8M359FHbzEZMvtKDMSCJenpY6jsewEw=',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/xo/xorg_sys_opengl/builder.sh'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(
    bash,
    coreutils,
    nix_expat,
    nix_libdrm,
    nix_libxext,
    nix_libxxf86vm,
  ),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='MIT',
)
