# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds numworks-udev-rules from an in-tree rules file referenced
# through udevRules with dontUnpack = true, so the derivation has no fetchable
# source.  Recreate the same rules file under $out/lib/udev/rules.d instead of
# importing the source-less derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/udev/rules.d"
cat > "$out/lib/udev/rules.d/50-numworks-calculator.rules" <<'EOF'
SUBSYSTEM=="usb", ATTR{idVendor}=="0483", ATTR{idProduct}=="a291", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="0483", ATTR{idProduct}=="df11", TAG+="uaccess"
EOF
chmod 644 "$out/lib/udev/rules.d/50-numworks-calculator.rules"'''
  )
)

nix_numworks_udev_rules = package(
  name='numworks-udev-rules',
  version='unstable-2020-08-31',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  needs_source_dir=False,
  synopsis='Udev rules for Numworks calculators',
  home_page='https://numworks.com',
  license='GPL-3.0-or-later',
)
