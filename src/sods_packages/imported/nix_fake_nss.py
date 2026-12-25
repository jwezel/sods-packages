# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines fake-nss with symlinkJoin over writeTextDir and runCommand:
# it generates a minimal /etc/passwd, /etc/group, and /etc/nsswitch.conf for
# containers and creates an empty /var/empty.  Recreate the generated tree
# directly instead of importing the source-less derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/etc" "$out/var/empty"
cat > "$out/etc/passwd" <<'EOF'
root:x:0:0:root user:/var/empty:/bin/sh
nobody:x:65534:65534:nobody:/var/empty:/bin/sh
EOF
cat > "$out/etc/group" <<'EOF'
root:x:0:
nobody:x:65534:
EOF
cat > "$out/etc/nsswitch.conf" <<'EOF'
hosts: files dns
EOF'''
  )
)

nix_fake_nss = package(
  name='fake-nss',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  impure_host_toolchain=True,
  synopsis='Minimal /etc/passwd, /etc/group, and /etc/nsswitch.conf for containers',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
