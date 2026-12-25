# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# The Nixpkgs recipe only copies static Highlight.js assets that are checked
# into nixpkgs itself (pkgs/misc/documentation-highlighter).  Fetch the exact
# pinned-revision files from the Nixpkgs repository and install them as-is.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out"
printf '%s\n' "${SODS_SOURCES:-}" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  cp -a "$path" "$out/$name"
done'''
  )
)

_REV = '23bf3288d87fd6d46b0f2ef6e7050b770839f5d6'
_BASE = (
  f'https://raw.githubusercontent.com/NixOS/nixpkgs/{_REV}'
  '/pkgs/misc/documentation-highlighter/'
)

nix_documentation_highlighter = package(
  name='documentation-highlighter',
  version='11.9.0',
  sources=(
    origin(
      name='highlight.pack.js',
      sha256='1mvzkgc5h91x4s1xsi0gfkpzd0kjhq99v4g8gjqr0rq7amwb2m3m',
      url=_BASE + 'highlight.pack.js',
    ),
    origin(
      name='LICENSE',
      sha256='1464ch7zs6i81g80w84v5655nxi32kz9ii9dr2bgd78xb4qi823c',
      url=_BASE + 'LICENSE',
    ),
    origin(
      name='loader.js',
      sha256='0g071mn64jl8132b79lqwqq7rlk69w76f3x77ssmxp1ifchnx8dv',
      url=_BASE + 'loader.js',
    ),
    origin(
      name='mono-blue.css',
      sha256='1n641r143877c7j0skzbff60pfk82qab8dgsci74gswqg3g8asq4',
      url=_BASE + 'mono-blue.css',
    ),
    origin(
      name='README.md',
      sha256='0nfavsfc0wzxfl1cd57ys9fxznbvhww4hrzjlb09fsk6haxh862m',
      url=_BASE + 'README.md',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis="Highlight.js sources for the Nix Ecosystem's documentation",
  home_page='https://highlightjs.org',
  license='BSD-3-Clause',
)
