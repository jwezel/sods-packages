# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_fira_mono import nix_fira_mono
from sods_packages.imported.nix_fira_sans import nix_fira_sans

# Nixpkgs builds fira as a symlinkJoin of fira-mono and fira-sans.  Merge the
# two already-packaged font families into one output.
_INSTALL = Shell(
  Text(
    r'''set -eu
mono=
sans=
while IFS='=' read -r key value; do
  case $key in
    fira-mono) mono=$value ;;
    fira-sans) sans=$value ;;
  esac
done <<EOF
$SODS_INPUTS
EOF
if [ -z "$mono" ] || [ -z "$sans" ]; then
  echo "fira: missing fira-mono or fira-sans input" >&2
  exit 1
fi
mkdir -p "$out"
cp -R "$mono/." "$out/"
chmod -R u+w "$out"
cp -R "$sans/." "$out/"
chmod -R u+w "$out"'''
  )
)

nix_fira = package(
  name='fira',
  version='4.301',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(
    nix_fira_mono,
    nix_fira_sans,
  ),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Font family including Fira Sans and Fira Mono',
  home_page='https://carrois.com/fira/',
  license='OFL-1.1',
)
