# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Shell

# Nixpkgs patches the SVN tree to rename the ``__unused__`` macro, which
# collides with glibc's ``__has_attribute(__unused__)`` check.
_PATCH = Shell(
  Text(
    'sed -i "s/__unused__/UNUSED/g" \\\n'
    '  c.c eiffel.c general.h lregex.c lua.c main.c options.c parse.c routines.c'
  )
)

nix_ctags = package(
  name='ctags',
  version='816',
  source=origin(
    name='code-r816',
    sha256='1h6bal800ymrx0ifxhzyf8jal7wjy7wz7nicwzspf9iaglbkfp8r',
    url='https://github.com/universal-ctags/ctags.git',
    method='git-fetch',
    commit='f68969d2f3f40f8b9755af7b39bb7c36a87fd8c7',
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=gnu_build_system.phases.skip('check').before(
    'configure', Phase('patch', (_PATCH,))
  ),
  configure_flags=(Text('--enable-tmpdir=/tmp'),),
  impure_host_toolchain=True,
  synopsis='Tool for fast source code browsing (exuberant ctags)',
  home_page='https://ctags.sourceforge.net/',
  license='GPL-2.0-or-later',
)
