# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import meson_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_glib import nix_glib
from sods_packages.imported.nix_meson import nix_meson
from sods_packages.imported.nix_ninja import nix_ninja
from sods_packages.imported.nix_sassc import nix_sassc

# The upstream release tarball ships pre-rendered PNG assets, so inkscape is
# not needed.  gnome_shell_gresource stays disabled to avoid the meson 1.12
# depend_files bug fixed by Nixpkgs' meson_1.12.patch.
_ARC_THEME_FLAGS = (
  Text(
    '-Dthemes=cinnamon,gnome-shell,gtk3,gtk4,metacity,plank,unity,xfwm'
  ),
  Text('-Dvariants=light,darker,dark,lighter'),
  Text('-Dcinnamon_version=5.4'),
  Text('-Dgnome_shell_version=43'),
)

nix_arc_theme = package(
  name='arc-theme',
  version='20221218',
  source=origin(
    name='arc-theme-20221218.tar.xz',
    sha256='1dj3fgsbfvpd7yyhg2aid9446snsa883ydmg50gkncmzk3nx08li',
    url='https://github.com/jnsh/arc-theme/releases/download/20221218/arc-theme-20221218.tar.xz',
    recursive=True,
    directory=True,
  ),
  build_system=meson_build_system,
  configure_flags=_ARC_THEME_FLAGS,
  inputs=(
    nix_glib,
    nix_meson,
    nix_ninja,
    nix_sassc,
  ),
  impure_host_toolchain=True,
  synopsis='Flat theme with transparent elements for GTK 3, GTK 2 and Gnome Shell',
  home_page='https://github.com/jnsh/arc-theme',
  license='GPL-3.0-only',
)
