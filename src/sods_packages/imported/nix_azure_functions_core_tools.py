# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds the CLI with buildDotnetModule and a 637-package NuGet
# dependency graph, which the importer will not expand.  Upstream also
# publishes a self-contained Linux release bundle with the .NET runtime, the
# language workers, and the templates already staged, so install that bundle
# directly.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/lib/azure-functions-core-tools" "$out/bin"
python3 -m zipfile -e "$src" "$out/lib/azure-functions-core-tools"
root="$out/lib/azure-functions-core-tools"
chmod -R u+w "$root"
python3 - "$root" <<'PY'
import os
import sys

root = sys.argv[1]
for directory, _, names in os.walk(root):
  for name in names:
    path = os.path.join(directory, name)
    try:
      with open(path, 'rb') as stream:
        header = stream.read(4)
    except OSError:
      continue
    if header == b'\x7fELF' or header[:2] == b'#!':
      os.chmod(path, 0o755)
PY
printf '#!/bin/sh\nexec "%s/lib/azure-functions-core-tools/func" "$@"\n' \
  "$out" > "$out/bin/func"
chmod 755 "$out/bin/func"'''
  )
)

nix_azure_functions_core_tools = package(
  name='azure-functions-core-tools',
  version='4.8.0',
  source=origin(
    name='Azure.Functions.Cli.linux-x64.4.8.0.zip',
    sha256='1vd5cpnqlb7ysvxxmzwicd9n7r8c5r19bcihy296yli1mgl0b5n6',
    url=(
      'https://github.com/Azure/azure-functions-core-tools/releases/download/'
      '4.8.0/Azure.Functions.Cli.linux-x64.4.8.0.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Command line tools for Azure Functions',
  home_page='https://github.com/Azure/azure-functions-core-tools',
  license='MIT',
)
