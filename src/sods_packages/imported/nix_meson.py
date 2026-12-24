# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Meson is pure Python but its source tree has no meson.build, so the GNU and
# meson build systems cannot install it.  Ship the package tree directly and
# expose a wrapper that runs it with the host Python interpreter.
_INSTALL = Text(
  'mkdir -p "$out/bin" "$out/lib"\n'
  'cp -a mesonbuild "$out/lib/"\n'
  'cp meson.py "$out/lib/meson.py"\n'
  'cat > "$out/bin/meson" <<\'WRAPPER\'\n'
  '#!/bin/sh\n'
  'root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)\n'
  'export PYTHONPATH="$root/lib${PYTHONPATH:+:$PYTHONPATH}"\n'
  'exec /usr/bin/python3 "$root/lib/meson.py" "$@"\n'
  'WRAPPER\n'
  'chmod 755 "$out/bin/meson"\n'
)

nix_meson = package(
  name='meson',
  version='1.12.1',
  source=origin(
    name='source',
    sha256='0ih7x1bx4m713xf4zirqcjrf2q18pagmgvmhngirhdhn861622ki',
    url='https://github.com/mesonbuild/meson/archive/refs/tags/1.12.1.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (Shell(_INSTALL),)),
  ),
  impure_host_toolchain=True,
  synopsis='Open source, fast and friendly build system made in Python',
  home_page='https://mesonbuild.com',
  license='Apache-2.0',
)
