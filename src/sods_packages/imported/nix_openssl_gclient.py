# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import UNPACK_SCRIPT, trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Build only the library used by the Python minimal runtime for its ssl/hashlib
# extension modules.  The host Perl and compiler from the impure toolchain
# bridge are enough to run OpenSSL's Configure script.
nix_openssl_gclient = package(
  name='openssl-gclient',
  version='3.5.9',
  source=origin(
    name='openssl-3.5.9.tar.gz',
    sha256='16l5xgqp1ii4vffbr8ap2wqbn8jqrm6x6aflzdvhvw7fw815cgv0',
    url=(
      'https://github.com/openssl/openssl/releases/download/'
      'openssl-3.5.9/openssl-3.5.9.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(UNPACK_SCRIPT),)),
    Phase(
      'configure',
      (
        Shell(
          Text(
            r'''set -eu
./config shared --prefix="$out" --libdir=lib --openssldir="$out/share/openssl"'''
          )
        ),
      ),
    ),
    Phase('build', (Shell(Text('make -j"${SODS_JOBS:-1}"')),)),
    Phase('install', (Shell(Text('make install')),)),
  ),
  impure_host_toolchain=True,
  synopsis='OpenSSL libraries for the gclient2nix Python runtime',
  home_page='https://www.openssl.org/',
  license='Apache-2.0',
)
