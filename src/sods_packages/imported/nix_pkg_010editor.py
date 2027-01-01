# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import copy_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# 010editor ships a self-contained prebuilt installer archive whose Qt and QML
# resources are loaded from the bundled opt/lib directory.  Install the
# unpacked tree and provide a wrapper that points the dynamic loader at it.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/opt" "$out/bin"\n'
    'cp -a "$src/." "$out/opt/"\n'
    'chmod -R u+w "$out/opt"\n'
    "printf '#!/bin/sh\\nunset QT_PLUGIN_PATH\\n"
    'export LD_LIBRARY_PATH="%s/opt/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\\n'
    'exec "%s/opt/010editor" "$@"\\n\' '
    '"$out" "$out" > "$out/bin/010editor"\n'
    'chmod +x "$out/bin/010editor"'
  )
)

nix_pkg_010editor = package(
  name='010editor',
  version='17.0.3',
  source=origin(
    name='source',
    sha256='16n1s1qklwm2rsskdi56yyzmacr47px1ww5xxzcka3ckz42k53wr',
    url='https://download.sweetscape.com/010EditorLinux64Installer17.0.3.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=copy_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Text and hex editor',
  home_page='https://www.sweetscape.com/010editor/',
  license='LicenseRef-nixos-unfree',
)
