# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cmake_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

# Upstream builds with configure.py, which the GNU build system cannot drive.
# Build the bundled CMake project and skip the documentation-only inputs.
_NINJA_FLAGS = (
  Text('-DBUILD_TESTING=OFF'),
  Text('-DCMAKE_BUILD_TYPE=Release'),
)

nix_ninja = package(
  name='ninja',
  version='1.13.2',
  source=origin(
    name='source',
    sha256='0lp9dmxbjyjwv089i8mgq3nvnhpbnsn01ifm05m9s47w7cifrl8g',
    url='https://github.com/ninja-build/ninja/archive/refs/tags/v1.13.2.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cmake_build_system,
  configure_flags=_NINJA_FLAGS,
  impure_host_toolchain=True,
  synopsis='Small build system with a focus on speed',
  home_page='https://ninja-build.org/',
  license='Apache-2.0',
)
