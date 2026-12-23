# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell

_FREETYPE_FLAGS = (
  Text('-DBUILD_SHARED_LIBS=ON'),
  Text('-DFT_DISABLE_ZLIB=ON'),
  Text('-DFT_DISABLE_BZIP2=ON'),
  Text('-DFT_DISABLE_PNG=ON'),
  Text('-DFT_DISABLE_HARFBUZZ=ON'),
  Text('-DFT_DISABLE_BROTLI=ON'),
)

# Consumers that prefer CMake package config files still expect the legacy
# FREETYPE_INCLUDE_DIRS variables.  Export them from the generated config.
_FREETYPE_CMAKE_COMPAT = Shell(
  Text('''config="$out/lib/cmake/freetype/freetype-config.cmake"
if [ -f "$config" ]; then
  cat >> "$config" <<'EOF'
get_filename_component(_FREETYPE_PREFIX "${CMAKE_CURRENT_LIST_DIR}/../../.." ABSOLUTE)
set(FREETYPE_INCLUDE_DIR_ft2build "${_FREETYPE_PREFIX}/include/freetype2")
set(FREETYPE_INCLUDE_DIR_freetype2 "${_FREETYPE_PREFIX}/include/freetype2")
set(FREETYPE_INCLUDE_DIRS "${_FREETYPE_PREFIX}/include/freetype2")
unset(_FREETYPE_PREFIX)
EOF
fi''')
)

nix_freetype = package(
  name='freetype',
  version='2.14.3',
  source=origin(
    name='freetype-2.14.3.tar.xz',
    sha256='0pssg1g7gfhirwlcqs47gsca7ib5rapl4v35xrl56cqkqhf4zg1n',
    url=(
      'https://download.savannah.gnu.org/releases/'
      'freetype/freetype-2.14.3.tar.xz'
    ),
  ),
  build_system=cmake_build_system,
  phases=cmake_build_system.phases.after(
    'install', Phase('freetype-cmake-compat', (_FREETYPE_CMAKE_COMPAT,))
  ),
  configure_flags=_FREETYPE_FLAGS,
  impure_host_toolchain=True,
  synopsis='Font rendering engine',
  home_page='https://www.freetype.org/',
  license='GPL-2.0-or-later',
)
