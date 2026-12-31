# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches the BDF and TTF release assets separately and installs them
# directly into share/fonts/misc and share/fonts/truetype.
_INSTALL = Shell(
  Text(
    r'''set -eu
bdf=$(printf '%s\n' "${SODS_SOURCES:-}" | sed -n 's/^zpix.bdf=//p')
ttf=$(printf '%s\n' "${SODS_SOURCES:-}" | sed -n 's/^zpix.ttf=//p')
if [ -z "$bdf" ] || [ -z "$ttf" ]; then
  echo "zpix-pixel-font: missing source assets" >&2
  exit 1
fi
install -Dm444 "$bdf" "$out/share/fonts/misc/zpix.bdf"
install -Dm444 "$ttf" "$out/share/fonts/truetype/zpix.ttf"'''
  )
)

nix_zpix_pixel_font = package(
  name='zpix-pixel-font',
  version='3.3.0',
  sources=(
    origin(
      name='zpix.bdf',
      sha256='0dmbzy02hvglsn5b2fwvkfyrrw7w4709xfpckicpqfhj84hv7288',
      url=(
        'https://github.com/SolidZORO/zpix-pixel-font/releases/download/'
        'v3.3.0/zpix.bdf'
      ),
    ),
    origin(
      name='zpix.ttf',
      sha256='0a786w3wqdcf33d237c3sg6y3hvw0jbwzqdzyfysr5xm9gcifyd6',
      url=(
        'https://github.com/SolidZORO/zpix-pixel-font/releases/download/'
        'v3.3.0/zpix.ttf'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis=(
    'Pixel font supporting multiple languages like English, Chinese and Japanese'
  ),
  home_page='https://github.com/SolidZORO/zpix-pixel-font/',
  license='unfree',
)
