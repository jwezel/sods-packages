# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the upstream antigravity-ide tarball in a buildFHSEnv with no
# top-level source, and SODS has no FHS environment builder.  Install the
# self-contained Electron bundle with the same layout buildVscode creates.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/antigravity-ide" "$out/bin"
cp -a . "$out/lib/antigravity-ide/"
chmod -R u+w "$out/lib/antigravity-ide"
sed -i "/ELECTRON=/iVSCODE_PATH='$out/lib/antigravity-ide'" \
  "$out/lib/antigravity-ide/bin/antigravity-ide"
ln -s "$out/lib/antigravity-ide/bin/antigravity-ide" "$out/bin/antigravity-ide"'''
  )
)

nix_antigravity_ide_fhs = package(
  name='antigravity-ide-fhs',
  version='2.10.0',
  source=origin(
    name='Antigravity-20IDE.tar.gz',
    sha256='17fh4k42zvb7m4chb0hwkpmk2l3xwpfv89b830cplbil58v60pgr',
    url='https://edgedl.me.gvt1.com/edgedl/release2/j0qc3/antigravity/stable/2.10.0-5643617398816768/linux-x64/Antigravity%20IDE.tar.gz',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  synopsis='Wrapped variant of antigravity-ide which launches in a FHS compatible environment, should allow for easy usage of extensions without nix-specific modifications',
  home_page='https://antigravity.google/product/antigravity-ide',
  license='',
)
