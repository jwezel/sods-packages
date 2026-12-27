# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Install the official prebuilt Rust compiler and standard library components
# for the same 1.99.1 toolchain Nixpkgs packages instead of building rustc from
# source inside the sandbox.  Cargo is a separate component package.
_INSTALL = Shell(
  Text(
    r'''set -eu
work="$TMPDIR/rust-dist"
mkdir -p "$work" "$out"
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  case "$name" in
    rust-std-1.99.1-x86_64-unknown-linux-gnu.tar.gz)
      archive="$TMPDIR/rust-std-dist"
      mkdir -p "$archive"
      tar xf "$path" -C "$archive"
      root=$(find "$archive" -maxdepth 1 -mindepth 1 -type d | head -n 1)
      cp -a "$root/rust-std-x86_64-unknown-linux-gnu/." "$out/"
      ;;
  esac
done
tar xf "$src" -C "$work"
root=$(find "$work" -maxdepth 1 -mindepth 1 -type d | head -n 1)
[ -n "$root" ] || {
  echo 'rustc: component directory not found in release archive' >&2
  exit 1
}
cp -a "$root/rustc/." "$out/"
chmod -R u+w "$out"'''
  )
)

nix_rustc_bootstrap = package(
  name='rustc-bootstrap',
  version='1.99.1',
  source=origin(
    name='rustc-1.99.1-x86_64-unknown-linux-gnu.tar.gz',
    sha256='0rj9j28bmmj4479jd0alnrbcr9k42c0ncad4w8agfdhnybkc1rw5',
    url='https://static.rust-lang.org/dist/rustc-1.99.1-x86_64-unknown-linux-gnu.tar.gz',
  ),
  sources=(
    origin(
      name='rust-std-1.99.1-x86_64-unknown-linux-gnu.tar.gz',
      sha256='04mvdjf127gnn2vy20f5lh8zpinx3fz7bjv2wllw0naak42hqafi',
      url='https://static.rust-lang.org/dist/rust-std-1.99.1-x86_64-unknown-linux-gnu.tar.gz',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Safe, concurrent, practical language (wrapper script)',
  home_page='https://www.rust-lang.org/',
  license='MIT OR Apache-2.0',
)
