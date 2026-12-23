# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_SDL2_FLAGS = (
  Text('-DSDL_SHARED=ON'),
  Text('-DSDL_STATIC=OFF'),
  Text('-DSDL_TEST=OFF'),
  Text('-DSDL_TESTS=OFF'),
  Text('-DSDL_X11=OFF'),
  Text('-DSDL_WAYLAND=OFF'),
  Text('-DSDL_ALSA=OFF'),
  Text('-DSDL_JACK=OFF'),
  Text('-DSDL_PULSEAUDIO=OFF'),
  Text('-DSDL_PIPEWIRE=OFF'),
  Text('-DSDL_ESD=OFF'),
  Text('-DSDL_ARTS=OFF'),
  Text('-DSDL_NAS=OFF'),
  Text('-DSDL_SNDIO=OFF'),
  Text('-DSDL_LIBSAMPLERATE=OFF'),
  Text('-DSDL_DBUS=OFF'),
  Text('-DSDL_IBUS=OFF'),
  Text('-DSDL_OPENGL=OFF'),
  Text('-DSDL_OPENGLES=OFF'),
  Text('-DSDL_VULKAN=OFF'),
  Text('-DSDL_KMSDRM=OFF'),
  Text('-DSDL_LIBUDEV=OFF'),
  Text('-DSDL_HIDAPI=OFF'),
  Text('-DSDL_CCACHE=OFF'),
  Text('-DSDL_RPI=OFF'),
  Text('-DSDL_VIVANTE=OFF'),
)

nix_sdl2 = package(
  name='SDL2',
  version='2.32.10',
  source=origin(
    name='source',
    sha256='0fi488fn86xq0a49mra5qp67kvndnhfv3gkpa212s6z47vzjlvv8',
    url=(
      'https://github.com/libsdl-org/SDL/archive/refs/tags/'
      'release-2.32.10.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_SDL2_FLAGS,
  impure_host_toolchain=True,
  synopsis='Cross-platform development library for multimedia applications',
  home_page='https://www.libsdl.org/',
  license='Zlib',
)
