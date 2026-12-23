# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_SDL3_FLAGS = (
  Text('-DSDL_SHARED=ON'),
  Text('-DSDL_STATIC=OFF'),
  Text('-DSDL_TEST_LIBRARY=OFF'),
  Text('-DSDL_TESTS=OFF'),
  Text('-DSDL_EXAMPLES=OFF'),
  Text('-DSDL_INSTALL_TESTS=OFF'),
  Text('-DSDL_ALSA=OFF'),
  Text('-DSDL_JACK=OFF'),
  Text('-DSDL_PIPEWIRE=OFF'),
  Text('-DSDL_PULSEAUDIO=OFF'),
  Text('-DSDL_SNDIO=OFF'),
  Text('-DSDL_OSS=OFF'),
  Text('-DSDL_DBUS=OFF'),
  Text('-DSDL_IBUS=OFF'),
  Text('-DSDL_LIBUDEV=OFF'),
  Text('-DSDL_LIBURING=OFF'),
  Text('-DSDL_HIDAPI=OFF'),
  Text('-DSDL_X11=OFF'),
  Text('-DSDL_WAYLAND=OFF'),
  Text('-DSDL_KMSDRM=OFF'),
  Text('-DSDL_VULKAN=OFF'),
  Text('-DSDL_OPENGL=OFF'),
  Text('-DSDL_OPENGLES=OFF'),
  Text('-DSDL_VIVANTE=OFF'),
  Text('-DSDL_RPI=OFF'),
  Text('-DSDL_ROCKCHIP=OFF'),
  Text('-DSDL_CCACHE=OFF'),
  Text('-DSDL_UNIX_CONSOLE_BUILD=ON'),
)

nix_sdl3 = package(
  name='SDL3',
  version='3.4.20',
  source=origin(
    name='source',
    sha256='0nvyiwai636zc2jvnxzdbsy3bh4x1amyp42gqg64fbin114y8770',
    url=(
      'https://github.com/libsdl-org/SDL/archive/refs/tags/'
      'release-3.4.20.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_SDL3_FLAGS,
  impure_host_toolchain=True,
  synopsis='Cross-platform development library',
  home_page='https://libsdl.org',
  license='Zlib',
)
