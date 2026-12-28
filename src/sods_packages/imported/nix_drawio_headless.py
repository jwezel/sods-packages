# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_drawio import nix_drawio
from sods_packages.imported.nix_xvfb_run import nix_xvfb_run

# Nixpkgs builds this package with writeTextFile: it is a generated wrapper
# script around drawio and xvfb-run, so there is no upstream source to fetch.
_INSTALL = Text(r'''set -eu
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
bash=$(input_path bash)
drawio=$(input_path drawio)
xvfb_run=$(input_path xvfb-run)
for required in "$bash" "$drawio" "$xvfb_run"; do
  if [ -z "$required" ]; then
    echo 'drawio-headless: missing input' >&2
    exit 1
  fi
done
mkdir -p "$out/bin"
cat > "$out/bin/drawio" <<WRAPPER
#!$bash/bin/sh
PATH="$drawio/bin:$xvfb_run/bin:$bash/bin:\${PATH:-/usr/bin:/bin}"
export PATH

# Electron really wants a configuration directory to not die with:
# "Error: Failed to get 'appData' path"
# so we give it some temp dir as XDG_CONFIG_HOME
tmpdir=\$(mktemp -d)

cleanup() {
  rm -rf "\$tmpdir"
}
trap cleanup EXIT

# Drawio needs to run in a virtual X session, because Electron
# refuses to work and dies with an unhelpful error message otherwise:
# "The futex facility returned an unexpected error code."
XDG_CONFIG_HOME="\$tmpdir" "$xvfb_run/bin/xvfb-run" --auto-display "$drawio/bin/drawio" "\$@"
WRAPPER
chmod 755 "$out/bin/drawio"
''')

nix_drawio_headless = package(
  name='drawio-headless',
  version='32.6.10',
  build_system=trivial_build_system,
  needs_source_dir=False,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    bash,
    nix_drawio,
    nix_xvfb_run,
  ),
  impure_host_toolchain=True,
  synopsis='xvfb wrapper around drawio',
  home_page='https://about.draw.io/',
  license='GPL-3.0-only',
)
