# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs import bash
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds write-darwin-bundle with writeTextFile: it is a generated
# script that writes a macOS .app bundle around a package binary and icon.
# There is no upstream source to fetch, so install the script directly.  The
# Nixpkgs recipe sources makeBinaryWrapper for executables that carry
# arguments; SODS has no binary wrapper hook, so generate a shell wrapper with
# the same extra arguments instead.
_INSTALL = Shell(
  Text(
    r'''set -eu
bash=$(printf '%s\n' "${SODS_INPUTS:-}" | sed -n 's/^bash=//p')
if [ -z "$bash" ]; then
  echo 'write-darwin-bundle: missing bash input' >&2
  exit 1
fi
mkdir -p "$out/bin"
{
  printf '#!%s/bin/bash\n' "$bash"
  cat <<'SODS_SCRIPT_EOF'
shopt -s nullglob

readonly prefix=$1
readonly name=$2
# TODO: support executables with spaces in their names
readonly execName=${3%% *} # Before the first space
[[ $3 =~ " " ]] && readonly execArgs=${3#* } # Everything after the first space
readonly icon=$4.icns
readonly squircle=${5:-1}
readonly plist=$prefix/Applications/$name.app/Contents/Info.plist
readonly binary=$prefix/bin/$execName
readonly bundleExecutable=$prefix/Applications/$name.app/Contents/MacOS/$name

cat > "$plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>CFBundleDevelopmentRegion</key>
	<string>English</string>
	<key>CFBundleExecutable</key>
	<string>$name</string>
	<key>CFBundleIconFile</key>
	<string>$icon</string>
	<key>CFBundleIconFiles</key>
	<array>
		<string>$icon</string>
	</array>
	<key>CFBundleIdentifier</key>
	<string>org.nixos.$name</string>
	<key>CFBundleInfoDictionaryVersion</key>
	<string>6.0</string>
	<key>CFBundleName</key>
	<string>$name</string>
	<key>CFBundlePackageType</key>
	<string>APPL</string>
	<key>CFBundleSignature</key>
	<string>???</string>
</dict>
</plist>
EOF

if [[ $squircle == 0 || $squircle == "false" ]]; then
  sed  '/CFBundleIconFiles/,\|</array>|d' -i "$plist"
fi

if [[ -n "$execArgs" ]]; then
  cat > "$bundleExecutable" <<WRAPPER
#!$BASH
exec "$binary" $execArgs "\$@"
WRAPPER
  chmod +x "$bundleExecutable"
else
  ln -s "$binary" "$bundleExecutable"
fi
SODS_SCRIPT_EOF
} > "$out/bin/write-darwin-bundle"
chmod 755 "$out/bin/write-darwin-bundle"'''
  )
)

nix_write_darwin_bundle = package(
  name='write-darwin-bundle',
  version='0',
  build_system=trivial_build_system,
  needs_source_dir=False,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(bash,),
  impure_host_toolchain=True,
  synopsis='Script that writes a macOS .app bundle for an executable and icon',
  home_page='https://github.com/NixOS/nixpkgs',
  license='MIT',
)
