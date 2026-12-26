# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# Nixpkgs graphicsmagick-imagemagick-compat is a source-less repack that
# symlinks the ImageMagick command names to GraphicsMagick's gm program.
# Build a compact GraphicsMagick from the official release tarball with all
# optional delegates disabled and install the compatibility links.
_CONFIGURE_FLAGS = (
  Text('--disable-shared'),
  Text('--enable-static'),
  Text('--disable-openmp'),
  Text('--with-quantum-depth=8'),
  Text('--without-bzlib'),
  Text('--without-fpx'),
  Text('--without-gs'),
  Text('--without-heif'),
  Text('--without-jbig'),
  Text('--without-jp2'),
  Text('--without-jpeg'),
  Text('--without-jxl'),
  Text('--without-lcms2'),
  Text('--without-libzip'),
  Text('--without-lzma'),
  Text('--without-magick-plus-plus'),
  Text('--without-mpeg2'),
  Text('--without-perl'),
  Text('--without-png'),
  Text('--without-tiff'),
  Text('--without-ttf'),
  Text('--without-webp'),
  Text('--without-wmf'),
  Text('--without-x'),
  Text('--without-xml'),
  Text('--without-zlib'),
  Text('--without-zstd'),
)

_INSTALL = Shell(
  Text(
    r'''set -eu
make install
if [ -d "$out/share/man" ]; then
  mkdir -p "$man/share"
  mv "$out/share/man" "$man/share/man"
fi
if [ -f "$man/share/man/man1/gm.1" ]; then
  gzip -n "$man/share/man/man1/gm.1"
fi
mkdir -p "$out/bin" "$man/share/man/man1"
for utility in animate composite conjure convert display identify import mogrify montage; do
  ln -sf "$out/bin/gm" "$out/bin/$utility"
  if [ -f "$man/share/man/man1/gm.1.gz" ]; then
    ln -sf "$man/share/man/man1/gm.1.gz" "$man/share/man/man1/$utility.1.gz"
  fi
done'''
  )
)

nix_graphicsmagick_imagemagick_compat = package(
  name='graphicsmagick-imagemagick-compat',
  version='1.3.49',
  source=origin(
    name='GraphicsMagick-1.3.49.tar.xz',
    sha256='10cwmwqi31dgr5722qdzc2qfi0bipj29zcv1a0qv85hiqc6hgyky',
    url='https://downloads.sourceforge.net/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
    urls=(
      'https://prdownloads.sourceforge.net/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
      'https://netcologne.dl.sourceforge.net/sourceforge/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
      'https://versaweb.dl.sourceforge.net/sourceforge/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
      'https://freefr.dl.sourceforge.net/sourceforge/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
      'https://osdn.dl.sourceforge.net/sourceforge/graphicsmagick/GraphicsMagick-1.3.49.tar.xz',
    ),
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check')
  .skip('make-dynamic-linker-cache')
  .skip('install-license-files')
  .skip('compress-documentation')
  .replace('install', (_INSTALL,)),
  configure_flags=_CONFIGURE_FLAGS,
  outputs=('out', 'man'),
  impure_host_toolchain=True,
  synopsis='Repack of GraphicsMagick that provides compatibility with ImageMagick interfaces',
  home_page='http://www.graphicsmagick.org',
  license='MIT',
)
