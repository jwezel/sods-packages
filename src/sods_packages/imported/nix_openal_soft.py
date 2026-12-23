# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

_OPENAL_FLAGS = (
  Text('-DALSOFT_DLOPEN=OFF'),
  Text('-DALSOFT_UTILS=OFF'),
  Text('-DALSOFT_EXAMPLES=OFF'),
  Text('-DALSOFT_TESTS=OFF'),
  Text('-DALSOFT_INSTALL_UTILS=OFF'),
  Text('-DALSOFT_INSTALL_EXAMPLES=OFF'),
  Text('-DALSOFT_INSTALL_HRTF_DATA=OFF'),
  Text('-DALSOFT_INSTALL_AMBDEC_PRESETS=OFF'),
  Text('-DALSOFT_INSTALL_CONFIG=OFF'),
  Text('-DALSOFT_BACKEND_PIPEWIRE=OFF'),
  Text('-DALSOFT_BACKEND_PULSEAUDIO=OFF'),
  Text('-DALSOFT_BACKEND_ALSA=OFF'),
  Text('-DALSOFT_BACKEND_OSS=OFF'),
  Text('-DALSOFT_BACKEND_SNDIO=OFF'),
  Text('-DALSOFT_BACKEND_JACK=OFF'),
  Text('-DALSOFT_BACKEND_PORTAUDIO=OFF'),
  Text('-DALSOFT_BACKEND_SDL3=OFF'),
  Text('-DALSOFT_BACKEND_SDL2=OFF'),
)

nix_openal_soft = package(
  name='openal-soft',
  version='1.24.3',
  source=origin(
    name='source',
    sha256='03nnlxq9dxaa8vlr3852x2shnpcrcpp56nz5zzpz1jjd7wabf1jm',
    url='https://github.com/kcat/openal-soft/archive/refs/tags/1.24.3.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_OPENAL_FLAGS,
  impure_host_toolchain=True,
  synopsis='OpenAL alternative',
  home_page='https://openal-soft.org/',
  license='LGPL-2.0-or-later',
)
