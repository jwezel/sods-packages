# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import zstd
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The NVIDIA driver is a self-extracting .run archive.  tuxclocker's nvidia
# plugin only links against libnvidia-ml (its nvml.h is bundled in the source),
# so extract that single library instead of unpacking the whole driver.
_EXTRACT = Shell(
  Text(
    r'''set -eu
skip=$(sed 's/^skip=//; t; d' "$src" | head -n 1)
tail -n +"$skip" "$src" | zstd -dc | tar xf - libnvidia-ml.so.620.85.02
mkdir -p "$out/lib"
install -m 755 libnvidia-ml.so.620.85.02 "$out/lib/"
ln -s libnvidia-ml.so.620.85.02 "$out/lib/libnvidia-ml.so.1"
ln -s libnvidia-ml.so.1 "$out/lib/libnvidia-ml.so"'''
  )
)

nix_nvidia_x11 = package(
  name='nvidia-x11',
  version='620.85.02',
  source=origin(
    name='NVIDIA-Linux-x86_64-620.85.02.run',
    sha256='0d75jm1viz2dlyrsil5l1sbyyr5qa2ad2l2npnwx98qcd4g8lkby',
    url='https://us.download.nvidia.com/XFree86/Linux-x86_64/620.85.02/NVIDIA-Linux-x86_64-620.85.02.run',
    urls=('https://download.nvidia.com/XFree86/Linux-x86_64/620.85.02/NVIDIA-Linux-x86_64-620.85.02.run',),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_EXTRACT,))),
  inputs=(zstd,),
  impure_host_toolchain=True,
  synopsis='X.org driver and kernel module for NVIDIA cards',
  home_page='https://www.nvidia.com/object/unix.html',
  license='',
)
