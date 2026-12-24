# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds cargo from the Rust source tree.  The upstream Rust project
# publishes an official prebuilt cargo component for x86_64-linux, which is the
# same 1.99.1 version Nixpkgs packages.  Use that release instead of trying to
# build the whole Rust compiler toolchain from source.
_INSTALL = Shell(
  Text(
    r'''set -eu
archive="$TMPDIR/cargo-dist"
mkdir -p "$archive" "$out"
tar xf "$src" -C "$archive"
root=$(find "$archive" -maxdepth 2 -type d -name cargo | head -n 1)
[ -n "$root" ] || {
  echo 'cargo: cargo directory not found in release archive' >&2
  exit 1
}
cp -a "$root/." "$out/"
chmod -R u+w "$out"'''
  )
)

nix_cargo = package(
  name='cargo',
  version='1.99.1',
  source=origin(
    name='cargo-1.99.1-x86_64-unknown-linux-gnu.tar.xz',
    sha256='12mxf2zawkji7lyz6rjmqz8lx3b5ql95r986zdg5jka094cm5wsk',
    url='https://static.rust-lang.org/dist/cargo-1.99.1-x86_64-unknown-linux-gnu.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis="Downloads your Rust project's dependencies and builds your project",
  home_page='https://crates.io',
  license='MIT OR Apache-2.0',
)
