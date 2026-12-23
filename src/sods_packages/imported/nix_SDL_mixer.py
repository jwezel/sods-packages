# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods_packages.imported.nix_sdl12_compat import nix_sdl12_compat

_SDL_MIXER_FLAGS = (
  Text('--disable-music-midi'),
  Text('--disable-music-mod'),
  Text('--disable-music-ogg'),
  Text('--disable-music-flac'),
  Text('--disable-music-mp3'),
)

nix_SDL_mixer = package(
  name='SDL_mixer',
  version='1.2.12-unstable-2026-11-29',
  source=origin(
    name='source',
    sha256='0d4hg4scd1w3c7xfgj9vhs6asqf2mbzk1dmg46la7dfj0qgq7ax9',
    url=(
      'https://github.com/libsdl-org/SDL_mixer/archive/'
      'f80faaf047ed51e61f9727b7dcc19048f94743d5.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check'),
  configure_flags=_SDL_MIXER_FLAGS,
  outputs=('out', 'dev'),
  inputs=(nix_sdl12_compat,),
  impure_host_toolchain=True,
  synopsis='SDL multi-channel audio mixer library',
  home_page='https://github.com/libsdl-org/SDL_mixer',
  license='Zlib',
)
