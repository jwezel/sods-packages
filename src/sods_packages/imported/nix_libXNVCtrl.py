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
from sods_packages.imported.nix_libxrandr import nix_libxrandr
from sods_packages.imported.nix_libxext import nix_libxext
from sods_packages.imported.nix_libx11 import nix_libx11
from sods_packages.imported.nix_libxau import nix_libxau
from sods_packages.imported.nix_libxrender import nix_libxrender
from sods_packages.imported.nix_xorgproto import nix_xorgproto

# Nixpkgs builds libXNVCtrl out of the nvidia-settings tree with a patched
# Makefile that also links a shared library.  Compile the single source file
# directly instead of configuring the full GTK settings application.
_BUILD_INSTALL = Shell(
  Text(
    r'''set -eu
cd src/libXNVCtrl
cc=${CC:-cc}
$cc -O2 -fPIC -DNV_LINUX -I. -c NVCtrl.c -o NVCtrl.o
ar rc libXNVCtrl.a NVCtrl.o
$cc -shared -Wl,-soname=libXNVCtrl.so.0 -o libXNVCtrl.so.0.0.0 NVCtrl.o -lXext -lX11
mkdir -p "$out/lib" "$out/include/NVCtrl"
install -m 644 libXNVCtrl.a "$out/lib/"
install -m 755 libXNVCtrl.so.0.0.0 "$out/lib/"
ln -s libXNVCtrl.so.0.0.0 "$out/lib/libXNVCtrl.so.0"
ln -s libXNVCtrl.so.0 "$out/lib/libXNVCtrl.so"
install -m 644 NVCtrl.h NVCtrlLib.h "$out/include/NVCtrl/"'''
  )
)

nix_libXNVCtrl = package(
  name='libXNVCtrl',
  version='620.85.02',
  source=origin(
    name='source',
    sha256='02rkcha7vn594srxkkz4jawxxjs7wa41yiw9gcfirq67z843dlhl',
    url='https://github.com/NVIDIA/nvidia-settings/archive/620.85.02.tar.gz',
    urls=('https://download.nvidia.com/XFree86/nvidia-settings/nvidia-settings-620.85.02.tar.bz2',),
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(GNU_ENVIRONMENT_SCRIPT), _BUILD_INSTALL)),
  ),
  inputs=(
    nix_libxrandr,
    nix_libxext,
    nix_libx11,
    nix_libxau,
    nix_libxrender,
    nix_xorgproto,
  ),
  impure_host_toolchain=True,
  synopsis='NVIDIA NV-CONTROL X extension',
  home_page='https://www.nvidia.com/object/unix.html',
  license='MIT',
)
