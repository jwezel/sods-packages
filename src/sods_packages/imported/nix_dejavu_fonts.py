# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds dejavu-fonts from source with fontforge and installs the
# generated TrueType files.  Upstream also publishes the official prebuilt
# TTF release archive for the same version, so extract and install its fonts
# directly.
_INSTALL = Shell(
  Text(
    r'''set -eu
python3 -m zipfile -e "$src" unpacked
mkdir -p "$out/share/fonts/truetype"
cp -a unpacked/*/ttf/*.ttf "$out/share/fonts/truetype/"
chmod -R u+w "$out/share/fonts/truetype"'''
  )
)

nix_dejavu_fonts = package(
  name='dejavu-fonts',
  version='2.37',
  source=origin(
    name='dejavu-fonts-ttf-2.37.zip',
    sha256='02lbj1mfj03g2cm003n06m7vmkf49r5dsqgz6nfia14y445k2xkm',
    url=(
      'https://github.com/dejavu-fonts/dejavu-fonts/releases/download/'
      'version_2_37/dejavu-fonts-ttf-2.37.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=True,
  synopsis='Typeface family based on the Bitstream Vera fonts',
  home_page='https://dejavu-fonts.github.io/',
  license='LicenseRef-nixos-free',
)
