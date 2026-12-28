# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds ``monaspace`` as a symlinkJoin of four release archives
# (static, frozen, variable, and nerdfonts), installing the font files into
# share/fonts/opentype or share/fonts/truetype depending on the variant.
_INSTALL = Shell(
  Text(
    r'''set -eu
install_fonts() {
  source_path=$1
  destination=$2
  mkdir -p "$out/share/fonts/$destination"
  find "$source_path" -type f \( -name '*.otf' -o -name '*.ttf' -o -name '*.woff' \) \
    -exec install -m644 -t "$out/share/fonts/$destination" {} +
}
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  case "$name" in
    static|nerdfonts) install_fonts "$path" opentype ;;
    frozen|variable) install_fonts "$path" truetype ;;
    *)
      echo "monaspace: unexpected source $name" >&2
      exit 1
      ;;
  esac
done'''
  )
)

nix_monaspace = package(
  name='monaspace',
  version='1.400',
  sources=(
    origin(
      name='static',
      sha256='0g5zbr1q3mbnvcnf1fxrwdrxcrznab2y3cyfwg04wnbf0r0h5f61',
      url=(
        'https://github.com/githubnext/monaspace/releases/download/v1.400/'
        'monaspace-static-v1.400.zip'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='frozen',
      sha256='10k7d3zxjvyz6cjp6sgp6glb025z1gjdirglc4ilnrlmg29ia75z',
      url=(
        'https://github.com/githubnext/monaspace/releases/download/v1.400/'
        'monaspace-frozen-v1.400.zip'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='variable',
      sha256='138rqvw5ajfdlrq0q3afspy2h2j1n53v4i5rq1h4w4xb48hb0x4z',
      url=(
        'https://github.com/githubnext/monaspace/releases/download/v1.400/'
        'monaspace-variable-v1.400.zip'
      ),
      recursive=True,
      directory=True,
    ),
    origin(
      name='nerdfonts',
      sha256='1a4c972yx950rbdfy9hbpjf78hiy0frzc29b07ag2qqlr7i8pnms',
      url=(
        'https://github.com/githubnext/monaspace/releases/download/v1.400/'
        'monaspace-nerdfonts-v1.400.zip'
      ),
      recursive=True,
      directory=True,
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Innovative superfamily of fonts for code',
  home_page='https://monaspace.githubnext.com/',
  license='OFL-1.1',
)
