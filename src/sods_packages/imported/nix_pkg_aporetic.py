# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import copy_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds aporetic by symlinkJoin-ing four Iosevka font variants, but
# the upstream repository archive already ships the generated fonts for each
# variant.  Install those prebuilt directories as the package output.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/share/fonts/truetype"\n'
    'cp -r "$src/aporetic-sans-mono" "$src/aporetic-sans" '
    '"$src/aporetic-serif-mono" "$src/aporetic-serif" '
    '"$out/share/fonts/truetype/"'
  )
)

nix_pkg_aporetic = package(
  name='aporetic',
  version='1.2.0',
  source=origin(
    name='source',
    sha256='05rafzzj6am41wn0mlgkw9s6s4wj5vxsds9hqz4wa4cnz45yw5nl',
    url='https://github.com/protesilaos/aporetic/archive/refs/tags/1.2.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=copy_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Custom build of Iosevka with different style and metrics than the default, successor to my "Iosevka Comfy" fonts\n',
  home_page='https://github.com/protesilaos/aporetic',
  license='OFL-1.1',
)
