# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl2 import nix_sdl2

_SDL2_MIXER_FLAGS = (
  Text('--disable-sdltest'),
  Text('--disable-music-mod-modplug'),
  Text('--disable-music-mod-xmp'),
  Text('--disable-music-midi-fluidsynth'),
  Text('--disable-music-gme'),
  Text('--disable-music-ogg-vorbis'),
  Text('--disable-music-ogg-tremor'),
  Text('--disable-music-flac-libflac'),
  Text('--disable-music-mp3-mpg123'),
  Text('--disable-music-opus'),
  Text('--disable-music-wavpack'),
)

nix_SDL2_mixer = package(
  name='SDL2_mixer',
  version='2.8.2',
  source=origin(
    name='source',
    sha256='1g62zzfpw5kzwxvh3wjm69aaiqbccyczv6jqphm74v6ar6fr2zcn',
    url='https://github.com/libsdl-org/SDL_mixer/archive/release-2.8.2.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=_SDL2_MIXER_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl2,),
  impure_host_toolchain=True,
  synopsis='SDL multi-channel audio mixer library',
  home_page='https://github.com/libsdl-org/SDL_mixer',
  license='Zlib',
)
