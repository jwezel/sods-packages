# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs exposes graphite-cli as a source-less buildFHSEnv wrapper around an
# unwrapped recipe that fetches the prebuilt npm tarball.  SODS has no FHS
# environment builder, so fetch the same tarball and install the binary
# directly.  The binary uses vercel/pkg and appends a virtual filesystem at
# fixed offsets, so it must not be stripped or patchelf'd.
_INSTALL = Shell(
  Text(
    r'''install -Dm755 bin/gt "$out/bin/gt"
ln -s gt "$out/bin/graphite-cli"'''
  )
)

nix_graphite_cli = package(
  name='graphite-cli',
  version='1.8.6',
  source=origin(
    name='graphite-cli-linux-x64-1.8.6.tgz',
    sha256='sha256-YnG3iw35ZEyGbB9vGdcnj0qkvUfyLuaIEB5l09hkRck=',
    url=(
      'https://registry.npmjs.org/@withgraphite/graphite-cli-linux-x64/-/'
      'graphite-cli-linux-x64-1.8.6.tgz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='CLI that makes creating stacked git changes fast & intuitive',
  home_page='https://graphite.dev/docs/graphite-cli',
  license='LicenseRef-nixos-unfree',
)
