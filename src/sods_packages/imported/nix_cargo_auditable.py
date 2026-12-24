# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Upstream publishes official prebuilt cargo-auditable binaries for each
# release.  Use the 0.7.7 x86_64-linux binary so the package does not need the
# crates.io dependency graph (which the importer does not vendor).
_INSTALL = Shell(
  Text(
    r'''set -eu
archive="$TMPDIR/cargo-auditable-dist"
mkdir -p "$archive" "$out/bin"
tar xf "$src" -C "$archive"
binary=$(find "$archive" -maxdepth 2 -type f -name cargo-auditable | head -n 1)
[ -n "$binary" ] || {
  echo 'cargo-auditable: binary not found in release archive' >&2
  exit 1
}
cp "$binary" "$out/bin/cargo-auditable"
chmod 755 "$out/bin/cargo-auditable"'''
  )
)

nix_cargo_auditable = package(
  name='cargo-auditable',
  version='0.7.7',
  source=origin(
    name='cargo-auditable-x86_64-unknown-linux-gnu.tar.xz',
    sha256='1p8n6knss6gyb7g472v9cy0bdamlpzdj8win6cirykn3qc43p3ac',
    url='https://github.com/rust-secure-code/cargo-auditable/releases/download/v0.7.7/cargo-auditable-x86_64-unknown-linux-gnu.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Tool to make production Rust binaries auditable',
  home_page='https://github.com/rust-secure-code/cargo-auditable',
  license='MIT OR Apache-2.0',
)
