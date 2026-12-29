# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds rfkill-udev from a local rfkill-hook.sh in the Nixpkgs tree
# (the derivation has no src attribute), replacing ``@shell@`` with the
# stdenv shell and writing a udev rule.  Fetch the hook from the pinned
# Nixpkgs revision and install the rule exactly as the Nixpkgs installPhase
# does.
_INSTALL = Text(r'''set -eu
mkdir -p "$out/etc/udev/rules.d" "$out/bin"
cat > "$out/etc/udev/rules.d/90-rfkill.rules" << EOF
  SUBSYSTEM=="rfkill", ATTR{type}=="wlan", RUN+="$out/bin/rfkill-hook.sh"
EOF
{
  printf '%s\n' '#!/bin/sh'
  tail -n +2 "$src"
} > "$out/bin/rfkill-hook.sh"
chmod 755 "$out/bin/rfkill-hook.sh"
''')

nix_rfkill_udev = package(
  name='rfkill-udev',
  version='0',
  source=origin(
    name='rfkill-hook.sh',
    sha256='1ibxz9hbzk71kc38k4s3zpmka6ry6cqkqc3xpp46xanx5rqzm5xz',
    url=(
      'https://raw.githubusercontent.com/NixOS/nixpkgs/'
      '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
      'pkgs/by-name/rf/rfkill_udev/rfkill-hook.sh'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Rules+hook for udev to catch rfkill state changes',
  home_page='http://wireless.kernel.org/en/users/Documentation/rfkill',
  license='MIT',
)
