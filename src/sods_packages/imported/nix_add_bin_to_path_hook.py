'''Setup hook that adds the package's bin directory to PATH.

Ported from Nixpkgs ``pkgs/by-name/ad/addBinToPathHook``.  The hook is a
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
# shellcheck shell=bash
# This setup hook add $out/bin to the PATH environment variable.

export PATH

addBinToPath () {
    # shellcheck disable=SC2154
    PATH="$out/bin:$PATH"
    export PATH
}

postHooks+=(addBinToPath)
SETUP_HOOK''')

nix_add_bin_to_path_hook = package(
  name='add-bin-to-path-hook',
  version='26.05pre-git',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='',
  home_page='',
  license='MIT',
)
