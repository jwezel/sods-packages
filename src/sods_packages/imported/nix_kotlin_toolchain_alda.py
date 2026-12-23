# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
python3 - "$src" "$out" <<'PY'
import os
import sys
import zipfile

archive, destination = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(archive) as bundle:
  for info in bundle.infolist():
    name = info.filename
    if not name.startswith('kotlinc/'):
      continue
    relative = name[len('kotlinc/'):]
    if not relative or name.endswith('/'):
      continue
    target = destination + '/' + relative
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with bundle.open(info) as source, open(target, 'wb') as output:
      output.write(source.read())
PY
chmod +x "$out/bin/"*'''
  )
)

nix_kotlin_toolchain_alda = package(
  name='kotlin-toolchain-alda',
  version='1.7.21',
  source=origin(
    name='kotlin-compiler-1.7.21.zip',
    sha256='8412b31b808755f0c0d336dbb8c8443fa239bf32ddb3cdb81b305b25f0ad279e',
    url='https://github.com/JetBrains/kotlin/releases/download/v1.7.21/kotlin-compiler-1.7.21.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Kotlin compiler for Alda',
  home_page='https://kotlinlang.org/',
  license='Apache-2.0',
)
