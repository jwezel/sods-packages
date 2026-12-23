# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_DBUS_FLAGS = (
  Text('-Dselinux=disabled'),
  Text('-Dapparmor=disabled'),
  Text('-Dsystemd=disabled'),
  Text('-Dlibaudit=disabled'),
  Text('-Dx11_autolaunch=disabled'),
  Text('-Ddoxygen_docs=disabled'),
  Text('-Dducktype_docs=disabled'),
  Text('-Dqt_help=disabled'),
  Text('-Dxml_docs=disabled'),
  Text('-Dmodular_tests=disabled'),
  Text('-Dmessage_bus=false'),
  Text('-Dtools=false'),
  Text('-Dstats=false'),
)

nix_dbus = package(
  name='dbus',
  version='1.16.4',
  source=origin(
    name='dbus-1.16.4.tar.xz',
    sha256='1b3x56qb851f60dmqcaz2cywl6ib27b114mpbxm9ddrcdi90b2yh',
    url='https://dbus.freedesktop.org/releases/dbus/dbus-1.16.4.tar.xz',
  ),
  build_system=meson_build_system,
  configure_flags=_DBUS_FLAGS,
  impure_host_toolchain=True,
  synopsis='Message bus system for interprocess communication',
  home_page='https://www.freedesktop.org/wiki/Software/dbus',
  license='AFL-2.1 OR GPL-2.0-or-later',
)
