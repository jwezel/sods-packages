# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs recipe is a symlinkJoin over these independent dotcolon font
# packages.  Each font ships its own archive, so fetch them all directly and
# install the OpenType files into one collection, matching the joined output.
_INSTALL = Shell(
  Text(
    r'''set -eu
install_dir="$out/share/fonts/opentype"
mkdir -p "$install_dir"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  install -D -m444 -t "$install_dir" "$path"/*.otf
done'''
  )
)

nix_dotcolon_fonts = package(
  name='dotcolon-fonts',
  version='0',
  sources=(
    origin(
      name='aileron',
      sha256='1hawb176dd90nq95q5blpmpv93v7qyl9fwldiqfpvbjr0a1krphy',
      url='https://dotcolon.net/files/fonts/aileron_0102.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='vegur',
      sha256='1w1csykf45hgiy7b7918qp6bqp4y3bq13cahi5cmx0zp8scgfrmh',
      url='https://dotcolon.net/files/fonts/vegur_0701.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='f5_6',
      sha256='1qfykpdhd8br9yrg4icn7wdfj6wysijyyj1cnswj7lnidkx99q0m',
      url='https://dotcolon.net/files/fonts/f5_6_0110.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='tenderness',
      sha256='03175rkbcy7mv9b4gwfliyq4r94mv2hh74hhlkvgmvyqx9dll0kg',
      url='https://dotcolon.net/files/fonts/tenderness_0601.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='medio',
      sha256='1d3hw6mfzfch1ikq9ay9db93z4cy1npfhhw1f0xmj69k7v09rq2b',
      url='https://dotcolon.net/files/fonts/medio_0200.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='ferrum',
      sha256='11s0fdiv313hfjvpgfx31q9jcslpg679amk4j162i0wran070cil',
      url='https://dotcolon.net/files/fonts/ferrum_0200.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='seshat',
      sha256='0r1v626zjm0az162k6cq2xiaqfwz8853p40dczrw8vf03h76n2jy',
      url='https://dotcolon.net/files/fonts/seshat_0100.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='penna',
      sha256='170zhaxi65gq52avlnqiwflgi44vaar2gdwjyib6fl588sf8jq3y',
      url='https://dotcolon.net/files/fonts/penna_0100.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='eunomia',
      sha256='0vhl46s8n5h5r71ghz05jn0dgxl3w1sb8d2x27l3qnlk8rm89pa5',
      url='https://dotcolon.net/files/fonts/eunomia_0200.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='route159',
      sha256='0dd58yjiy4awhj9xa9giqkf1cpjgmzcrgsjg45zvl6abdl2z52fl',
      url='https://dotcolon.net/files/fonts/route159_110.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='f1_8',
      sha256='0pflwnlnmc7194sh3fjhgwb5fsr6yh4kgv1qca58y0l5czqldvd5',
      url='https://note.com/api/v2/attachments/download/d83b2c4ec63d7826acaa76725d261ff4',
      recursive=True,
      directory=True,
    ),
    origin(
      name='nacelle',
      sha256='1snhv3k25bamcbc9719pw3799k8rliq4fw373lc40n4z5hz2r13v',
      url='https://dotcolon.net/files/fonts/nacelle_100.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='melete',
      sha256='0k9b0xk1ndvb58qyik4kjza5pp2wyngg9szn7ahdvjsfrls6sp6b',
      url='https://dotcolon.net/files/fonts/melete_0200.zip',
      recursive=True,
      directory=True,
    ),
    origin(
      name='fa_1',
      sha256='1mx96jkp3znvh5sabhrvl01k0yv274bq014shgr8yp8qjg0pxwh4',
      url='https://dotcolon.net/files/fonts/fa_1_0100.zip',
      recursive=True,
      directory=True,
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Font Collection by Sora Sagano',
  home_page='https://dotcolon.net/',
  license='CC0-1.0 OR OFL-1.1',
)
