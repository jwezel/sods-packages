# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash, coreutils
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_jq import nix_jq

# Nixpkgs' ``tusc-sh`` attribute is a writeShellApplication wrapper around an
# inner derivation that unpacks the tusc.sh GitHub archive and installs
# ``bin/tusc.sh``.  The wrapper exposes no source of its own, so fetch the same
# upstream archive (tag 1.1.1, NAR hash from the pinned recipe) and recreate
# both the script and the ``tusc`` launcher with the recipe's runtime inputs.
# The recipe's curl runtime input is omitted: its SODS import chain currently
# fails in publicsuffix-list, while tusc's own build installs only shell files.
_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  while IFS='=' read -r name path; do
    if [ "$name" = "$1" ]; then
      printf '%s\n' "$path"
      return 0
    fi
  done <<EOF
${SODS_INPUTS:-}
EOF
  return 1
}
bash_path=$(input_path bash)
coreutils_path=$(input_path coreutils)
jq_path=$(input_path jq)
for value in "$bash_path" "$coreutils_path" "$jq_path"; do
  if [ -z "$value" ]; then
    echo 'tusc: missing runtime input' >&2
    exit 1
  fi
done
mkdir -p "$out/bin"
install -Dm755 "$src/tusc.sh" "$out/bin/tusc.sh"
{
  printf '#!%s/bin/bash\n' "$bash_path"
  printf 'set -o errexit\nset -o nounset\nset -o pipefail\n'
  printf 'export PATH="%s/bin:%s/bin:%s/bin:%s/bin:$PATH"\n' \
    "$out" "$coreutils_path" "$jq_path" "$bash_path"
  printf 'tusc.sh "$@"\n'
} > "$out/bin/tusc"
chmod 755 "$out/bin/tusc"'''
  )
)

nix_tusc = package(
  name='tusc',
  version='1.1.1',
  source=origin(
    name='source',
    sha256='sha256-EKlcE+rsVh5lUd8dQzAwXDjiUvrrud5yWfF6JWSZQFE=',
    url='https://github.com/adhocore/tusc.sh/archive/1.1.1.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  needs_source_dir=False,
  inputs=(bash, coreutils, nix_jq),
  impure_host_toolchain=True,
  synopsis='Tus 1.0.0 client protocol implementation for bash',
  home_page='https://github.com/adhocore/tusc.sh',
  license='MIT',
)
