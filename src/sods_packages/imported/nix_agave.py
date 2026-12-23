# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches each Agave font variation as a separate release asset and
# installs the files directly into share/fonts/truetype without unpacking or
# compiling anything.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/fonts/truetype"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  install -Dm644 "$path" "$out/share/fonts/truetype/$name"
done'''
  )
)

nix_agave = package(
  name='agave',
  version='39',
  sources=(
    origin(
      name='Agave-Regular.ttf',
      sha256='1xz2sbj62ya4hgj539ap1jqlgyjrvp2lrwc22ic9p3r4zhqb34xl',
      url='https://github.com/agarick/agave/releases/download/39/Agave-Regular.ttf',
    ),
    origin(
      name='Agave-Bold.ttf',
      sha256='17l235va2xcbil9al5dm6m17yvpp796xdvh14cg6vwsl9gr96k10',
      url='https://github.com/agarick/agave/releases/download/39/Agave-Bold.ttf',
    ),
    origin(
      name='Agave-Bold-parenbulged.ttf',
      sha256='1r6jbyp2fpyy0h8zpbbifxzlrfccyp3593pfwm91walrb57bhnwv',
      url='https://github.com/agarick/agave/releases/download/39/Agave-Bold-parenbulged.ttf',
    ),
    origin(
      name='Agave-Bold-zeroslashed.ttf',
      sha256='12s9c3ra95akx7p6n78f56jy5x09rs0myvz57a5nvgc7gxrnkq6i',
      url='https://github.com/agarick/agave/releases/download/39/Agave-Bold-zeroslashed.ttf',
    ),
    origin(
      name='Agave-Bold-zeroslashed-parenbulged.ttf',
      sha256='1gpgi6slvq7xm3w29hza1znq23l0hm1haqxrly1hfy0cvzq6ygfa',
      url=(
        'https://github.com/agarick/agave/releases/download/39/'
        'Agave-Bold-zeroslashed-parenbulged.ttf'
      ),
    ),
    origin(
      name='Agave-Regular-parenbulged.ttf',
      sha256='000hshcfh861g0z74yybgdy5yik14ly2hwa0y79q1yqknpn98vsq',
      url=(
        'https://github.com/agarick/agave/releases/download/39/'
        'Agave-Regular-parenbulged.ttf'
      ),
    ),
    origin(
      name='Agave-Regular-zeroslashed.ttf',
      sha256='0b6svnccx3bazcii4rsj7rpmbjmnmrc10808nr3an4zdridxzqv1',
      url=(
        'https://github.com/agarick/agave/releases/download/39/'
        'Agave-Regular-zeroslashed.ttf'
      ),
    ),
    origin(
      name='Agave-Regular-zeroslashed-parenbulged.ttf',
      sha256='0hkpjh3m1j0xnf693rsyiwhrpryjli6zspfrk2607wyz3wzg7a26',
      url=(
        'https://github.com/agarick/agave/releases/download/39/'
        'Agave-Regular-zeroslashed-parenbulged.ttf'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='TrueType monospaced typeface designed for X environments',
  home_page='https://b.agaric.net/page/agave',
  license='MIT OR OFL-1.1',
)
