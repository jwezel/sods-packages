# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_jq import nix_jq
from sods_packages.imported.nix_nurl import nix_nurl

# Nixpkgs' swiftpm2nix is a shell script shipped in the Nixpkgs checkout and
# wrapped with jq and nurl on PATH.  Fetch the script from the pinned Nixpkgs
# revision and install a wrapper that adds the SODS jq/nurl/coreutils inputs.
_NIXPKGS_URL = (
  'https://raw.githubusercontent.com/NixOS/nixpkgs/'
  '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6/'
  'pkgs/development/compilers/swift/by-name/sw/swiftpm2nix/swiftpm2nix.sh'
)

_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p' | head -n 1)
coreutils=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^coreutils=//p' | head -n 1)
jq=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^jq=//p' | head -n 1)
nurl=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^nurl=//p' | head -n 1)
for value in "$bash" "$coreutils" "$jq" "$nurl"; do
  if [ -z "$value" ]; then
    echo "swiftpm2nix: missing input path" >&2
    exit 1
  fi
done
mkdir -p "$out/bin" "$out/libexec"
cp "$src" "$out/libexec/swiftpm2nix"
chmod 644 "$out/libexec/swiftpm2nix"
cat > "$out/bin/swiftpm2nix" <<EOF
#!$bash/bin/bash
export PATH='$jq/bin':'$nurl/bin':'$coreutils/bin':"\${PATH:-/usr/bin:/bin}"
export HOME="\${HOME:-/homeless-shelter}"
exec '$bash/bin/bash' '$out/libexec/swiftpm2nix' "\$@"
EOF
chmod 755 "$out/bin/swiftpm2nix"'''
  )
)

nix_swiftpm2nix = package(
  name='swiftpm2nix',
  version='0',
  source=origin(
    name='swiftpm2nix.sh',
    sha256='sha256-AWUfee49vISJdPwqZ4Qykrp5XJ7cYb5UktBG7xEMIgA=',
    url=_NIXPKGS_URL,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, nix_jq, nix_nurl),
  impure_host_toolchain=True,
  synopsis='Generate a Nix expression to fetch swiftpm dependencies',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
