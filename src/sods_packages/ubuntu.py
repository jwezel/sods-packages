'''Ubuntu runtime libraries needed by prebuilt binary packages.'''

from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import Package, package
from sods.pkgs.phases import Phase, Phases, Shell

_ARCHIVE = 'https://archive.ubuntu.com/ubuntu/'

_EXTRACT = Text(
  'mkdir -p "$out/lib"\n'
  'dpkg-deb -x "$src" unpacked\n'
  'cp -a unpacked/usr/lib/x86_64-linux-gnu/. "$out/lib/"\n'
  'chmod -R u+w "$out"\n'
)


def _library(
  name: str,
  version: str,
  filename: str,
  sha256: str,
  *,
  inputs: tuple[Package, ...] = (),
  synopsis: str,
) -> Package:
  return package(
    name=name,
    version=version,
    source=origin(
      name='source',
      sha256=sha256,
      url=f'{_ARCHIVE}{filename}',
    ),
    build_system=trivial_build_system,
    phases=Phases.of(Phase('install', (Shell(_EXTRACT),))),
    inputs=inputs,
    impure_host_toolchain=True,
    synopsis=synopsis,
    home_page='https://www.ubuntu.com/',
    license='LGPL-2.1-or-later',
  )


datrie = _library(
  'datrie',
  '0.2.13',
  'pool/main/libd/libdatrie/libdatrie1_0.2.13-3build1_amd64.deb',
  '0izl4y3jaagsf5nhgnca4w1pl7srz5p1rkiqpm7sqgj11vj69q8s',
  synopsis='Double-array trie library',
)

graphite2 = _library(
  'graphite2',
  '1.3.14',
  'pool/main/g/graphite2/libgraphite2-3_1.3.14-2ubuntu0.24.04.1_amd64.deb',
  '1jqlx6xx3w4pnc7f4y4w9cgk9yk93mam1xf2ww763mkhcq7yl4r4',
  synopsis='Font rendering engine for complex scripts',
)

pixman = _library(
  'pixman',
  '0.42.2',
  'pool/main/p/pixman/libpixman-1-0_0.42.2-1build1_amd64.deb',
  '089l47dp14iivz6kq79wh17bh266pw4axmcxmgp1aij29hf97hnr',
  synopsis='Pixel manipulation library',
)

thai = _library(
  'thai',
  '0.1.29',
  'pool/main/libt/libthai/libthai0_0.1.29-2build1_amd64.deb',
  '022mmzk4m97l9q9ddj8xs3l70r5a00c1ajb49rvlnjpqqm2p1njs',
  inputs=(datrie,),
  synopsis='Thai language support library',
)

xcb_render = _library(
  'xcb-render',
  '1.15',
  'pool/main/libx/libxcb/libxcb-render0_1.15-1ubuntu2_amd64.deb',
  '1ibjq8amj002755jnjn5lknnpyvihdp215p4l9g3ns8sidka10vx',
  synopsis='X C Binding render extension',
)

harfbuzz = _library(
  'harfbuzz',
  '8.3.0',
  'pool/main/h/harfbuzz/libharfbuzz0b_8.3.0-2ubuntu0.1_amd64.deb',
  '1mbsszcgvf6qpq2b6jy6llz5jpqlnba8prp87my8ypln96wm0brm',
  inputs=(graphite2,),
  synopsis='OpenType text shaping engine',
)

cairo = _library(
  'cairo',
  '1.18.0',
  'pool/main/c/cairo/libcairo2_1.18.0-3build1_amd64.deb',
  '0dmvdc7mydyf2hi77zj3ysn2vrsn7c57p4xv9116xzw9d0q0p5cn',
  inputs=(pixman, xcb_render),
  synopsis='2D graphics library',
)

pango = _library(
  'pango',
  '1.52.1',
  'pool/main/p/pango1.0/libpango-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb',
  '03ff81zazk2g0w7lgp82ma2jhavi5vc3lm4jy62rx2x75h59jhlg',
  inputs=(thai, harfbuzz),
  synopsis='Internationalized text layout library',
)

pangoft2 = _library(
  'pangoft2',
  '1.52.1',
  'pool/main/p/pango1.0/libpangoft2-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb',
  '19p9x0rln6byzcbf7bb7a0m0i9mj8q965pzqd28888ky8rlv0cb4',
  inputs=(pango,),
  synopsis='FreeType 2 backend for Pango',
)

pangocairo = _library(
  'pangocairo',
  '1.52.1',
  'pool/main/p/pango1.0/libpangocairo-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb',
  '1mrqb5vib57d8ik896ya81zqp3yaf92v6z706wj87jlsl3g585rp',
  inputs=(pango, pangoft2, cairo),
  synopsis='Cairo backend for Pango',
)

UBUNTU_LIBRARIES: tuple[tuple[str, Package], ...] = (
  ('datrie', datrie),
  ('graphite2', graphite2),
  ('pixman', pixman),
  ('thai', thai),
  ('xcb-render', xcb_render),
  ('harfbuzz', harfbuzz),
  ('cairo', cairo),
  ('pango', pango),
  ('pangoft2', pangoft2),
  ('pangocairo', pangocairo),
)
