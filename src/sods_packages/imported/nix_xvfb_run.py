# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, gawk, which
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_getopt import nix_getopt
from sods_packages.imported.nix_util_linux_minimal import nix_util_linux_minimal
from sods_packages.imported.nix_xauth import nix_xauth
from sods_packages.imported.nix_xvfb import nix_xvfb

# Nixpkgs builds xvfb-run with a plain installPhase that copies the Arch
# script and wraps it with a PATH containing the X tools; the importer's GNU
# build system cannot run it because the source snapshot ships no Makefile.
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
[ -n "$bash" ] || {
  echo 'xvfb-run: bash input is missing' >&2
  exit 1
}
path=
while IFS='=' read -r name entry; do
  if [ -d "$entry/bin" ]; then
    case ":$path:" in
      *":$entry/bin:"*) ;;
      *) path=${path:+$path:}$entry/bin ;;
    esac
  fi
done <<EOF
$SODS_INPUTS
EOF
mkdir -p "$out/bin" "$out/share/man/man1"
{
  printf '#!%s/bin/sh\n' "$bash"
  printf 'PATH="%s${PATH:+:$PATH}"\n' "$path:"
  printf 'export PATH\n'
  tail -n +2 "$src/trunk/xvfb-run"
} > "$out/bin/xvfb-run"
chmod 755 "$out/bin/xvfb-run"
install -m644 "$src/trunk/xvfb-run.1" "$out/share/man/man1/xvfb-run.1"
''')

nix_xvfb_run = package(
  name='xvfb-run',
  version='1+g87f6705',
  source=origin(
    name='source',
    sha256='1yslhw9l2qf5bwkbfd3spgjknb8kayvjjhvid3kxw9902vcksj18',
    url='https://github.com/archlinux/svntogit-packages/archive/87f67054c49b32511893acd22be94c47ecd44b4a.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  needs_source_dir=False,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  inputs=(
    bash,
    gawk,
    nix_getopt,
    nix_util_linux_minimal,
    nix_xauth,
    nix_xvfb,
    which,
  ),
  impure_host_toolchain=True,
  synopsis='Convenience script to run a virtualized X-Server',
  home_page='https://github.com/archlinux/svntogit-packages',
  license='GPL-2.0-only',
)
