# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs wraps the prebuilt upstream .deb in a buildFHSEnv wrapper, so the
# root attribute exposes no fetchable source.  Install the upstream Debian
# package directly and point its launchers and desktop entries at the store
# output; keep the bundled runtime libraries alongside the binaries.
_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/beyond-identity-unpacked"
mkdir -p "$unpacked" "$out/bin" "$out/share" "$out/opt/beyond-identity"
dpkg-deb -x "$src" "$unpacked"
rm -rf "$unpacked/usr/share/doc"
cp -a "$unpacked/usr/bin/." "$out/bin/"
cp -a "$unpacked/usr/share/." "$out/share/"
cp -a "$unpacked/opt/beyond-identity/bin" "$out/opt/beyond-identity/"
if [ -d "$unpacked/opt/beyond-identity/lib" ]; then
  cp -a "$unpacked/opt/beyond-identity/lib" "$out/opt/beyond-identity/"
fi
for file in "$out/opt/beyond-identity/bin"/*; do
  [ -e "$file" ] || continue
  ln -sf "$file" "$out/bin/$(basename "$file")"
done
chmod -R u+w "$out"
for desktop in "$out/share/applications/"*.desktop; do
  [ -f "$desktop" ] || continue
  sed -i "s#/usr/bin/#$out/bin/#g" "$desktop"
  sed -i "s#/opt/#$out/opt/#g" "$desktop"
done
for script in "$out/opt/beyond-identity/bin/byndid-web" \
  "$out/opt/beyond-identity/bin/byndid-pgp" "$out/bin/beyond-identity"; do
  [ -f "$script" ] || continue
  sed -i "s#/opt/#$out/opt/#g" "$script"
done'''
  )
)

nix_beyond_identity = package(
  name='beyond-identity',
  version='2.97.0-0',
  source=origin(
    name='beyond-identity_2.97.0-0_amd64.deb',
    sha256='sha512-aOQi0hG7AZ3lIAPCDgGAjqVmNCuqFC62CjI9XPLBpvbxBgr2yi7alP952i31MufzzruzVweoQb8SWgNIHq/zIw==',
    url=(
      'https://packages.beyondidentity.com/public/linux-authenticator/'
      'deb/ubuntu/pool/focal/main/b/be/beyond-identity_2.97.0-0/'
      'beyond-identity_2.97.0-0_amd64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Passwordless MFA identities for workforces, customers, and developers',
  home_page='https://www.beyondidentity.com',
  license='LicenseRef-nixos-unfree',
)
