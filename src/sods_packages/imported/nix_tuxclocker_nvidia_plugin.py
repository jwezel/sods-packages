# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libXNVCtrl import nix_libXNVCtrl
from sods_packages.imported.nix_gettext import nix_gettext
from sods_packages.imported.nix_libxext import nix_libxext
from sods_packages.imported.nix_libx11 import nix_libx11
from sods_packages.imported.nix_boost import nix_boost
from sods_packages.imported.nix_libxau import nix_libxau
from sods_packages.imported.nix_meson import nix_meson
from sods_packages.imported.nix_ninja import nix_ninja
from sods_packages.imported.nix_openssl import nix_openssl
from sods_packages.imported.nix_pkg_config import nix_pkg_config
from sods_packages.imported.nix_python_hwdata import nix_python_hwdata
from sods_packages.imported.nix_xorgproto import nix_xorgproto
from sods_packages.imported.nix_python3 import nix_python3
from sods_packages.imported.nix_nvidia_x11 import nix_nvidia_x11

nix_tuxclocker_nvidia_plugin = package(
  name='tuxclocker-nvidia-plugin',
  version='1.5.1-unstable-2026-08-19',
  source=origin(
    name='source',
    sha256='09ci7a99pvi0hj4pid5ykcn31ylc672z16vxfv2kq5ymvz7fkhhl',
    url='https://github.com/Lurkki14/tuxclocker.git',
    method='git-fetch',
    commit='c7c9021e6c32f3df581f266ccab4275d29810be1',
    recursive=True,
    directory=True,
    submodules=True,
  ),
  build_system=meson_build_system,
  configure_flags=(
    Text('-Ddaemon=false'),
    Text('-Dgui=false'),
    Text('-Drequire-nvidia=true'),
    Text('-Dplugins-cpu=false'),
  ),
  inputs=(
    nix_libXNVCtrl,
    nix_gettext,
    nix_libxext,
    nix_libx11,
    nix_boost,
    nix_libxau,
    nix_meson,
    nix_ninja,
    nix_openssl,
    nix_pkg_config,
    nix_python_hwdata,
    nix_xorgproto,
    nix_python3,
    nix_nvidia_x11,
  ),
  impure_host_toolchain=True,
  synopsis='Qt overclocking tool for GNU/Linux',
  home_page='https://github.com/Lurkki14/tuxclocker',
  license='GPL-3.0-only',
)
