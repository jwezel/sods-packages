# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines keychron-udev-rules with writeTextFile: a source-less
# derivation whose content is the inline udev rules text.  Recreate the same
# rules file under $out/lib/udev/rules.d instead of importing the source-less
# derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/udev/rules.d"
cat > "$out/lib/udev/rules.d/69-keychron.rules" <<'EOF'
KERNEL=="hidraw*", SUBSYSTEM=="hidraw", ATTRS{idVendor}=="3434", MODE="0660", TAG+="uaccess"
KERNEL=="event*", SUBSYSTEM=="input", ENV{ID_VENDOR_ID}=="3434", ENV{ID_INPUT_JOYSTICK}=="*?", ENV{ID_INPUT_JOYSTICK}=""
EOF
chmod 644 "$out/lib/udev/rules.d/69-keychron.rules"'''
  )
)

nix_keychron_udev_rules = package(
  name='keychron-udev-rules',
  version='0-unstable-2026-01-07',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Keychron Keyboard Udev Rules, fixes issues with keyboard detection on Linux & permissions on Keychron Launcher',
  license='MIT',
  needs_source_dir=False,
)
