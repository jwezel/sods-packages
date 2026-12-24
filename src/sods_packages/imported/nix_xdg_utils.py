# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

nix_xdg_utils = package(
  name='xdg-utils',
  version='1.2.1',
  source=origin(
    name='source',
    sha256='0hnb523hiz8wy6gffapys6vw7h1xq50li0s31mvyv4v5nmp2bhg7',
    url='https://gitlab.freedesktop.org/api/v4/projects/xdg%2Fxdg-utils/repository/archive.tar.gz?sha=refs%2Ftags%2Fv1.2.1',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('configure', (Shell(Text('./configure --prefix="$out"')),)),
    Phase(
      'build',
      (
        Shell(
          Text(
            'for script in xdg-desktop-menu xdg-desktop-icon xdg-mime '
            'xdg-icon-resource xdg-open xdg-email xdg-screensaver '
            'xdg-settings; do\n'
            '  : > "scripts/$script.txt"\n'
            'done\n'
            'make -C scripts scripts'
          )
        ),
      ),
    ),
    Phase(
      'install',
      (
        Shell(
          Text(
            'make -C scripts install '
            'bindir="$out/bin" mandir="$out/share/man"'
          )
        ),
      ),
    ),
  ),
  impure_host_toolchain=True,
  synopsis='Set of command line tools that assist applications with a variety of desktop integration tasks',
  home_page='https://www.freedesktop.org/wiki/Software/xdg-utils/',
  license='MIT',
)
