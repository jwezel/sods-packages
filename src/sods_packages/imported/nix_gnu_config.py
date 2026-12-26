# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs' gnu-config has no single archive source: its unpackPhase copies two
# files fetched from the upstream config.git repository at a pinned commit.
# Fetch the same files directly and install them.
_INSTALL = Shell(
  Text(
    r'''set -eu
sub=$(printf '%s\n' "$SODS_SOURCES" | sed -n 's/^config.sub-948ae97=//p')
if [ -z "$sub" ]; then
  echo 'gnu-config: missing config.sub source' >&2
  exit 1
fi
install -Dm755 "$src" "$out/config.guess"
install -Dm755 "$sub" "$out/config.sub"'''
  )
)

_REV = '948ae97ca5703224bd3eada06b7a69f40dd15a02'

nix_gnu_config = package(
  name='gnu-config',
  version='2024-01-01',
  source=origin(
    name='config.guess-948ae97',
    sha256='sha256-ZByuPAx0xJNU0+3gCfP+vYD+vhUBp3wdn6yNQsxFtss=',
    url=f'https://cgit.git.savannah.gnu.org/cgit/config.git/plain/config.guess?id={_REV}',
    urls=(
      f'https://git.savannah.gnu.org/cgit/config.git/plain/config.guess?id={_REV}',
    ),
  ),
  sources=(
    origin(
      name='config.sub-948ae97',
      sha256='sha256-/jovMvuv9XhIcyVJ9I2YP9ZSYCTsLw9ancdcL0NZo6Y=',
      url=f'https://cgit.git.savannah.gnu.org/cgit/config.git/plain/config.sub?id={_REV}',
      urls=(
        f'https://git.savannah.gnu.org/cgit/config.git/plain/config.sub?id={_REV}',
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Attempt to guess a canonical system name',
  home_page='https://savannah.gnu.org/projects/config',
  license='GPL-3.0',
)
