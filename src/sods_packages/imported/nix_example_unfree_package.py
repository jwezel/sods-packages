# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines hello-unfree (pname example-unfree-package) as a source-less
# derivation: dontUnpack = true and an installPhase that writes a greeting
# script.  Write the script directly instead of fetching a source.
_INSTALL = Shell(
  Text('''mkdir -p "$out/bin"
cat > "$out/bin/hello-unfree" <<'HELLO_UNFREE'
#!/bin/sh
echo "Hello, you are running an unfree system!"
HELLO_UNFREE
chmod +x "$out/bin/hello-unfree"''')
)

nix_example_unfree_package = package(
  name='example-unfree-package',
  version='1.0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Example package with unfree license (for testing)',
  home_page='',
  license='unfree',
)
