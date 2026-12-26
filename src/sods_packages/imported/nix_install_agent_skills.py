'''Setup hook that installs Agent skills into the correct directories.

Ported from Nixpkgs ``pkgs/by-name/in/installAgentSkills``.  The hook is a
generated script rather than a fetched source, so the install phase writes it
directly into ``$out/nix-support/setup-hook``.
'''

from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Text(r'''mkdir -p "$out/nix-support"
cat > "$out/nix-support/setup-hook" <<'SETUP_HOOK'
# shellcheck shell=bash

# Setup hook for the `installAgentSkills` package
# Example usage in a derivation:
#
#   { ..., installAgentSkills, ... }:
#   stdenv.mkDerivation {
#     ...
#     nativeBuildInputs = [ installAgentSkills ];
#     ...
#   }
#
# This hook also provides an `installSkill` function that can be used to install
# skills manually into their respective folder
#
# Reference on skills standard here:
#   https://github.com/agentskills/agentskills
#
#   An agent "skill" is structured:
#     - SKILL.md - required: metadata + instructions
#     - scripts/ - optional: executable code
#     - references/ - optional: documentation
#     - assets/ - optional: templates
#     - ... - optional additional files/directories
#

preInstallHooks+=(installSkills)

installSkill() {
  if (($# != 1 && $# != 2)); then
    nixErrorLog "expected 1 or 2 arguments!"
    nixErrorLog "usage: installSkill skillDir [skillBase]"
    nixErrorLog "where skillDir is \`dirname $1\` and skillBase is the skill parent directory"
    nixErrorLog "unless set otherwise, skillBase=\$pname"
    exit 1
  fi

  local skillName
  skillName=$(basename -- "$1")
  local base="${2:-${pname-}}"

  if [ -z "$base" ]; then
    nixErrorLog "error: no skillBase given and \$pname is unset"
    exit 1
  fi

  if [ ! -d "$1" ]; then
    nixErrorLog "expected ${skillName} to be a directory"
    exit 1
  fi

  if [ ! -f "$1/SKILL.md" ]; then
    nixErrorLog "error: ${skillName} doesn't contain a SKILL.md file"
    exit 1
  fi

  local destdir="$out/share/skills/${base}"
  local target="$destdir/$skillName"
  if [ -e "$target" ]; then
    nixErrorLog "error: $target already exists"
    exit 1
  fi

  nixInfoLog "installing skill $1"
  mkdir -p "$destdir"
  cp -RLT -- "$1" "$target"
}

installSkills() {
  if [ "${dontInstallAgentSkills-}" == 1 ]; then return; fi

  # Fixed-output derivations like goModules can inherit this hook through nativeBuildInputs.
  # Installing skills there would alter the output and break its hash.
  if [ -n "${outputHash-}" ]; then return; fi

  (
    shopt -s globstar nullglob
    for skill in **/SKILL.md; do
      installSkill "$(dirname -- "$skill")"
    done
  )
}
SETUP_HOOK''')

nix_install_agent_skills = package(
  name='install-agent-skills',
  version='26.05pre-git',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Tools to install Agent skills into the correct directories',
  home_page='',
  license='MIT',
)
