# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The source build requires Rust 2024 edition and Cargo's v3 resolver, which
# the bootstrap host toolchain (rustc 1.75) cannot parse.  Upstream publishes a
# self-contained linux-gnu release binary for the same tag; install it directly.
_INSTALL = Shell(
  Text(
    'mkdir -p "$out/bin" "$TMPDIR/unpack"\n'
    'tar -xJf "$src" -C "$TMPDIR/unpack"\n'
    'cp "$TMPDIR/unpack/arf-console-x86_64-unknown-linux-gnu/arf" "$out/bin/arf"\n'
    'chmod 755 "$out/bin/arf"'
  )
)

nix_arf = package(
  name='arf',
  version='0.7.2',
  source=origin(
    name='arf-console-x86_64-unknown-linux-gnu.tar.xz',
    sha256='142zrjplsq1l481lv2nr14hfslay0i1xxm0v2adfqfaxfb1ag16b',
    url='https://github.com/eitsupi/arf/releases/download/v0.7.2/arf-console-x86_64-unknown-linux-gnu.tar.xz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Alternative R Frontend — a modern R console written in Rust',
  home_page='https://github.com/eitsupi/arf',
  license='MIT',
)
