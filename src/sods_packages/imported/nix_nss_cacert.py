# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import (
  PYTHON_ENVIRONMENT_SCRIPT,
  trivial_build_system,
)
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_buildcatrust import nix_buildcatrust
from sods_packages.imported.nix_python3 import nix_python3

# Nixpkgs builds nss-cacert from a single certdata.txt file with a custom
# buildcatrust build and four outputs; the generated gnu build system tried to
# untar the plain text source and run make.
_UNPACK = Text('cp "$src" certdata.txt')

_BUILD = Text('''mkdir -p unbundled hashed
buildcatrust \\
  --certdata_input certdata.txt \\
  --ca_bundle_output ca-bundle.crt \\
  --ca_standard_bundle_output ca-no-trust-rules-bundle.crt \\
  --ca_unpacked_output unbundled \\
  --ca_hashed_unpacked_output hashed \\
  --p11kit_output ca-bundle.trust.p11-kit''')

_INSTALL = Text('''install -D -t "$out/etc/ssl/certs" ca-bundle.crt
install -D -t "$out/etc/ssl/certs" ca-no-trust-rules-bundle.crt
install -D -t "$p11kit/etc/ssl/trust-source" ca-bundle.trust.p11-kit
install -D -t "$unbundled/etc/ssl/certs" unbundled/*.crt
mkdir -p "$hashed/etc/ssl/certs/"
cp -P hashed/* "$hashed/etc/ssl/certs/"''')

nix_nss_cacert = package(
  name='nss-cacert',
  version='3.131.1',
  source=origin(
    name='certdata.txt',
    sha256='04751gbvbki9kqpk1nmvhg25gxsap0fhcl7lx93wf4nw839b9hiy',
    url=(
      'https://hg-edge.mozilla.org/projects/nss/raw-file/NSS_3_131_1_RTM/'
      'lib/ckfw/builtins/certdata.txt'
    ),
    urls=(
      'https://raw.githubusercontent.com/nss-dev/nss/refs/tags/'
      'NSS_3_131_1_RTM/lib/ckfw/builtins/certdata.txt',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (Shell(_UNPACK),)),
    Phase('build', (Shell(PYTHON_ENVIRONMENT_SCRIPT), Shell(_BUILD))),
    Phase('install', (Shell(_INSTALL),)),
  ),
  outputs=('out', 'unbundled', 'p11kit', 'hashed'),
  inputs=(
    nix_buildcatrust,
    nix_python3,
  ),
  impure_host_toolchain=True,
  synopsis='Bundle of X.509 certificates of public Certificate Authorities (CA)',
  home_page='https://firefox-source-docs.mozilla.org/security/nss/runbooks/rootstore.html#root-store-consumers',
  license='MPL-2.0',
)
