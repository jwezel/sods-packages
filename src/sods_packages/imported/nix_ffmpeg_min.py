# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  CONFIGURE_SCRIPT,
  GNU_ENVIRONMENT_SCRIPT,
  gnu_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell

# MakeMKV 2.1.0 links against libavcodec/libavutil from FFmpeg 8; FFmpeg 9
# removed AVCodec.ch_layouts.  Build only the audio decoders, parsers and
# protocols MakeMKV needs and give each shared library an rpath to its own
# directory so transitive libav* dependencies resolve at runtime.
_FFMPEG_RPATH = Shell(
  Text('export LDFLAGS="-Wl,-rpath,$out/lib${LDFLAGS:+ $LDFLAGS}"')
)

nix_ffmpeg_min = package(
  name='ffmpeg-min',
  version='8.1.3',
  source=origin(
    name='ffmpeg-8.1.3.tar.xz',
    sha256='sha256-cTjSjJbZ0+OvTuPYytcnQfj/tA2pDBESI13qPs0xeKM=',
    url='https://ffmpeg.org/releases/ffmpeg-8.1.3.tar.xz',
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.replace(
    'configure',
    (Shell(GNU_ENVIRONMENT_SCRIPT), _FFMPEG_RPATH, Shell(CONFIGURE_SCRIPT)),
  ).skip('check'),
  configure_flags=(
    Text('--disable-programs'),
    Text('--disable-doc'),
    Text('--disable-debug'),
    Text('--disable-network'),
    Text('--disable-autodetect'),
    Text('--disable-x86asm'),
    Text('--disable-everything'),
    Text('--enable-pic'),
    Text('--enable-shared'),
    Text('--disable-static'),
    Text('--enable-decoder=mlp,truehd,flac,ac3,eac3,dts,aac'),
    Text('--enable-encoder=flac,ac3,eac3'),
    Text('--enable-parser=mlp,ac3,dca,aac,flac'),
    Text('--enable-protocol=file'),
  ),
  impure_host_toolchain=True,
  synopsis='Minimal FFmpeg libraries for MakeMKV',
  home_page='https://ffmpeg.org/',
  license='GPL-2.0-or-later',
)
