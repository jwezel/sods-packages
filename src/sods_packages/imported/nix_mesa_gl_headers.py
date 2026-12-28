# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs installs three GL headers from the Mesa tree with a custom
# installPhase and disables the build, so the importer's GNU build system
# cannot drive it.
_INSTALL = Text(r'''for header in include/GL/internal/dri_interface.h include/EGL/eglext_angle.h include/EGL/eglmesaext.h; do
  install -Dm444 "$src/$header" "$out/$header"
done
''')

nix_mesa_gl_headers = package(
  name='mesa-gl-headers',
  version='25.1.0',
  source=origin(
    name='source',
    sha256='02py91snk7xbsvfvvasiyy6nprn06v4ghc2hp5x933qlwgl3wljj',
    url='https://gitlab.freedesktop.org/api/v4/projects/mesa%2Fmesa/repository/archive.tar.gz?sha=refs%2Ftags%2Fmesa-25.1.0',
    recursive=True,
    directory=True,
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (Shell(_INSTALL),))),
  impure_host_toolchain=True,
  synopsis='Open source 3D graphics library',
  home_page='https://www.mesa3d.org/',
  license='MIT',
)
