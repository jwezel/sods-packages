# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_libffi import nix_libffi
from sods_packages.imported.nix_pcre2 import nix_pcre2
from sods_packages.imported.nix_zlib import nix_zlib

_GLIB_FLAGS = (
  Text('-Dtests=false'),
  Text('-Dinstalled_tests=false'),
  Text('-Dintrospection=disabled'),
  Text('-Ddocumentation=false'),
  Text('-Dman-pages=disabled'),
  Text('-Ddtrace=disabled'),
  Text('-Dsystemtap=disabled'),
  Text('-Dsysprof=disabled'),
  Text('-Dlibmount=disabled'),
  Text('-Dselinux=disabled'),
  Text('-Dlibelf=disabled'),
  Text('-Dnls=disabled'),
  Text('-Doss_fuzz=disabled'),
)

nix_glib = package(
  name='glib',
  version='2.82.4',
  source=origin(
    name='glib-2.82.4.tar.xz',
    sha256='02f7hzqxzcmqnq66sak5jfyv23w3l52b0417k9gd2k4nzrvhip9p',
    url='https://download.gnome.org/sources/glib/2.82/glib-2.82.4.tar.xz',
  ),
  build_system=meson_build_system,
  configure_flags=_GLIB_FLAGS,
  inputs=(nix_pcre2, nix_libffi, nix_zlib),
  impure_host_toolchain=True,
  synopsis='Low-level core library that forms the basis of GTK+ and GNOME',
  home_page='https://wiki.gnome.org/Projects/GLib',
  license='LGPL-2.1-or-later',
)
