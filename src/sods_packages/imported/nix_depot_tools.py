# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.pkgs.buildsystems import copy_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package

# The pinned gclient2nix recipe uses depot_tools only as the source of its
# gclient_eval/gclient_utils modules.  The Gitiles archive at the same revision
# has the same NAR hash as the Nixpkgs fetchgit checkout.
nix_depot_tools = package(
  name='depot-tools',
  version='604a436d',
  source=origin(
    name='depot_tools-604a436d8af23ca0b9fd3d1d8be193fc9a4679f6.tar.gz',
    sha256='1cahyz83zwwkfb1ybqk9i4qq8rwiy0vf6lk1kzk03l13mvynmlml',
    url=(
      'https://chromium.googlesource.com/chromium/tools/depot_tools/'
      '+archive/604a436d8af23ca0b9fd3d1d8be193fc9a4679f6.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=copy_build_system,
  impure_host_toolchain=True,
  synopsis='Chromium depot_tools checkout for gclient2nix',
  home_page='https://chromium.googlesource.com/chromium/tools/depot_tools/',
  license='BSD-3-Clause',
)
