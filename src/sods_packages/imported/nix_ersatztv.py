# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds ErsatzTV with buildDotnetModule and a ~900-node NuGet
# dependency graph, which exceeds the importer limit.  Upstream also publishes
# a self-contained Linux release with the native executables and their runtime
# libraries, which is what this package installs.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/opt/ersatztv" "$out/bin"
tar xf "$src" --strip-components=1 -C "$out/opt/ersatztv"
chmod -R u+w "$out/opt/ersatztv"
chmod 755 "$out/opt/ersatztv/ErsatzTV" \
  "$out/opt/ersatztv/ErsatzTV.Scanner" \
  "$out/opt/ersatztv/ersatztv-channel"
for name in ErsatzTV ErsatzTV.Scanner ersatztv-channel; do
  ln -s "../opt/ersatztv/$name" "$out/bin/$name"
done'''
  )
)

nix_ersatztv = package(
  name='ersatztv',
  version='26.15.0',
  source=origin(
    name='ErsatzTV-Legacy-v26.15.0-linux-x64.tar.gz',
    sha256='0p11cdb7djvkn0lwfcm1kqs13jqf8ydm2zbaw3yxrk8qf0vz3x92',
    url=(
      'https://github.com/ErsatzTV/legacy/releases/download/'
      'v26.15.0/ErsatzTV-Legacy-v26.15.0-linux-x64.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Stream custom live channels using your own media',
  home_page='https://ersatztv.org/',
  license='Zlib',
)
