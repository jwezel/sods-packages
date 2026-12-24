# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_unzip import nix_unzip

# Nixpkgs builds chromedriver on Linux as part of Chromium from the gclient
# dependency tree in info.json (hundreds of pinned gitiles repositories, gn and
# ninja).  The official Chrome for Testing release publishes the same
# chromedriver binary for linux64, which the Nixpkgs darwin recipe already
# packages from the same bucket.
_INSTALL = Shell(
  Text(
    r'''set -eu
install -Dm555 chromedriver "$out/bin/chromedriver"
install -Dm644 LICENSE.chromedriver "$out/share/licenses/chromedriver/LICENSE.chromedriver"
install -Dm644 THIRD_PARTY_NOTICES.chromedriver \
  "$out/share/licenses/chromedriver/THIRD_PARTY_NOTICES.chromedriver"'''
  )
)

nix_chromedriver = package(
  name='chromedriver',
  version='159.0.8154.107',
  source=origin(
    name='chromedriver-linux64.zip',
    sha256='sha256-ozjVDLFpzyi9atJLMjhNTqxIK8JHEa4VDdrAUtmtp3A=',
    url=(
      'https://storage.googleapis.com/chrome-for-testing-public/'
      '159.0.8154.107/linux64/chromedriver-linux64.zip'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(nix_unzip,),
  impure_host_toolchain=True,
  synopsis='WebDriver server for running Selenium tests on Chrome',
  home_page='https://chromedriver.chromium.org/',
  license='BSD-3-Clause',
)
