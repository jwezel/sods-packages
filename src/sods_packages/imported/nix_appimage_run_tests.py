# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_appimage_run import nix_appimage_run
from sods_packages.imported.nix_xdg_utils import nix_xdg_utils

_SAMPLE_APPIMAGE = origin(
  name='appimagetool-x86_64.AppImage',
  sha256='04ws94q71bwskmhizhwmaf41ma4wabvfgjgkagr8wf3vakgv866r',
  url='https://github.com/AppImage/AppImageKit/releases/download/12/appimagetool-x86_64.AppImage',
)

_OWDTEST_APPIMAGE = origin(
  name='owdtest.AppImage.gz',
  sha256='0py9zxxw2cqhipjvj86h5jrbizp65xc095fnj1bmxypz3ivpsjhh',
  url='https://github.com/NixOS/nixpkgs/files/10099048/owdtest.AppImage.gz',
)

_RUN_TESTS = Text(r'''set -eu
input_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
$SODS_INPUTS
EOF
  return 1
}
source_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
$SODS_SOURCES
EOF
  return 1
}
sample_appimage=$(source_path appimagetool-x86_64.AppImage)
owdtest_appimage=$(source_path owdtest.AppImage.gz)
appimage_run=$(input_path appimage-run)
if [ -z "$sample_appimage" ] || [ -z "$owdtest_appimage" ] || [ -z "$appimage_run" ]; then
  echo "appimage-run-tests: missing test input" >&2
  exit 1
fi
export HOME=$(mktemp -d)
set -x

# regression test for #101137, must come first
LANG=fr_FR appimage-run "$sample_appimage" --list "$sample_appimage"

# regression test for #108426
cp "$sample_appimage" foo.appImage
LANG=fr_FR appimage-run "$sample_appimage" --list foo.appImage
cp "$owdtest_appimage" owdtest.AppImage.gz
gunzip owdtest.AppImage.gz
appimage-run owdtest.AppImage

# Verify desktop entry
XDG_DATA_DIRS="$appimage_run/share"
export XDG_DATA_DIRS
[ "$(xdg-mime query default application/vnd.appimage)" = 'appimage-run.desktop' ]

set +x
touch "$out"
''')

nix_appimage_run_tests = package(
  name='appimage-run-tests',
  version='0',
  build_system=trivial_build_system,
  sources=(_SAMPLE_APPIMAGE, _OWDTEST_APPIMAGE),
  phases=Phases.of(Phase('install', (Shell(_RUN_TESTS),))),
  inputs=(
    nix_appimage_run,
    nix_xdg_utils,
  ),
  impure_host_toolchain=True,
  synopsis='Tests for appimage-run',
  home_page='https://appimage.org/',
  license='MIT',
)
