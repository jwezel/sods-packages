# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs recipe uses buildDotnetModule with a 414-package dependency
# graph, above the importer's limit.  Upstream publishes ilspycmd as a .NET
# tool pointer package; its linux-x64 package is a self-contained Native AOT
# binary, so install that directly.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/share/ilspycmd" "$out/bin" unpacked
python3 -m zipfile -e "$src" unpacked
cp -a unpacked/tools/any/linux-x64/. "$out/share/ilspycmd/"
chmod -R u+w "$out/share/ilspycmd"
chmod 755 "$out/share/ilspycmd/ilspycmd"
ln -s ../share/ilspycmd/ilspycmd "$out/bin/ilspycmd"
"$out/bin/ilspycmd" --version'''
  )
)

nix_ilspycmd = package(
  name='ilspycmd',
  version='11.2',
  source=origin(
    name='ilspycmd.linux-x64.11.2.0.10050.nupkg',
    sha256='sha256-W+OvhoOekwddED5bT+xzpje41w5JyX6vBD6+VbfHgA0=',
    url=(
      'https://api.nuget.org/v3-flatcontainer/ilspycmd.linux-x64/'
      '11.2.0.10050/ilspycmd.linux-x64.11.2.0.10050.nupkg'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis=(
    'Tool for decompiling .NET assemblies and generating portable PDBs'
  ),
  home_page='https://github.com/icsharpcode/ILSpy',
  license='MIT',
)
