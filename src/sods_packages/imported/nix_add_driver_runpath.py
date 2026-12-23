'''Setup hook that sets RUNPATH for hardware driver libraries.

Ported from Nixpkgs ``pkgs/by-name/ad/addDriverRunpath``.  The hook is a
generated script rather than a fetched source, so the install phase writes it
directly into ``$out/nix-support/setup-hook``.
'''

from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Text('''mkdir -p "$out/nix-support"
cat > "$out/nix-support/setup-hook" <<'SETUP_HOOK'
# Set RUNPATH so that driver libraries in /run/opengl-driver(-32)/lib can be found.
# This is needed to not rely on LD_LIBRARY_PATH which does not work with setuid
# executables. Fixes https://github.com/NixOS/nixpkgs/issues/22760. It must be run
# in postFixup because RUNPATH stripping in fixup would undo it. Note that patchelf
# actually sets RUNPATH not RPATH, which applies only to dependencies of the binary
# it set on (including for dlopen), so the RUNPATH must indeed be set on these
# libraries and would not work if set only on executables.
addDriverRunpath() {
    local forceRpath=

    while [ $# -gt 0 ]; do
        case "$1" in
            --) shift; break;;
            --force-rpath) shift; forceRpath=1;;
            --*)
                echo "addDriverRunpath: ERROR: Invalid command line" \\
                     "argument: $1" >&2
                return 1;;
            *) break;;
        esac
    done

    for file in "$@"; do
        if ! isELF "$file"; then continue; fi
        local origRpath="$(patchelf --print-rpath "$file")"
        patchelf --set-rpath "/run/opengl-driver/lib:$origRpath" ${forceRpath:+--force-rpath} "$file"
    done
}
SETUP_HOOK''')

nix_add_driver_runpath = package(
  name='add-driver-runpath-hook',
  version='26.05pre-git',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='MIT',
)
