# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_openjdk_bin_alda import nix_openjdk_bin_alda
from sods_packages.imported.nix_unzip import nix_unzip

_UNPACK = Shell(
  Text(
    r'''set -eu
mkdir -p unpacked
unzip -q "$src" -d unpacked'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
input_path() {
  printf '%s\n' "$SODS_INPUTS" | sed -n "s/^$1=//p" | head -n 1
}
java_home=$(input_path openjdk-bin-alda)
if [ -z "$java_home" ]; then
  echo 'android-sdk-cmdline-tools: missing openjdk-bin-alda input' >&2
  exit 1
fi
sdk_root="$out/libexec/android-sdk"
cmdline_tools="$sdk_root/cmdline-tools/24.0"
mkdir -p "$sdk_root/cmdline-tools" "$sdk_root/licenses" "$out/bin"
cp -a unpacked/cmdline-tools/. "$cmdline_tools/"
chmod -R u+w "$cmdline_tools"
for program in "$cmdline_tools/bin/"*; do
  [ -f "$program" ] || continue
  case "$program" in
    *.unwrapped|*/sdkmanager) continue ;;
  esac
  if [ -x "$program" ] && grep -q JAVA_HOME "$program" 2>/dev/null; then
    mv "$program" "$program.unwrapped"
    cat > "$program" <<EOF
#!/bin/sh
export ANDROID_HOME="$sdk_root"
export ANDROID_SDK_ROOT="$sdk_root"
export JAVA_HOME="$java_home"
export PATH="$java_home/bin:\$PATH"
exec "$program.unwrapped" "\$@"
EOF
    chmod +x "$program"
  fi
done
rm -f "$cmdline_tools/bin/sdkmanager"
cat > "$cmdline_tools/bin/sdkmanager" <<EOF
#!/bin/sh
export ANDROID_HOME="$sdk_root"
export ANDROID_SDK_ROOT="$sdk_root"
export JAVA_HOME="$java_home"
export PATH="$java_home/bin:\$PATH"
exec "$java_home/bin/java" \
  -Dcom.android.sdkmanager.toolsdir="$cmdline_tools" \
  \$JAVA_OPTS \$SDKMANAGER_OPTS \
  -classpath "$cmdline_tools/lib/sdklib/tools.sdklib.jar:$cmdline_tools/lib/avdmanager-classpath.jar" \
  com.android.sdklib.tool.sdkmanager.SdkManagerCli \
  --sdk_root="$sdk_root" "\$@"
EOF
chmod +x "$cmdline_tools/bin/sdkmanager"
for program in "$cmdline_tools/bin/"*; do
  [ -f "$program" ] && [ -x "$program" ] || continue
  case "$program" in
    *.unwrapped) continue ;;
  esac
  ln -s "$program" "$out/bin/$(basename "$program")"
done'''
  )
)

nix_android_sdk_cmdline_tools = package(
  name='android-sdk-cmdline-tools',
  version='24.0',
  source=origin(
    name='commandlinetools-linux-17093898_latest.zip',
    sha256='sha1-AE/r9PwcCKQpw6i7mBHOW0jGllI=',
    url='https://dl.google.com/android/repository/commandlinetools-linux-17093898_latest.zip',
  ),
  build_system=trivial_build_system,
  phases=Phases.of(
    Phase('unpack', (_UNPACK,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_unzip,
    nix_openjdk_bin_alda,
  ),
  impure_host_toolchain=True,
  license_free=False,
  synopsis='Android SDK tools, packaged in Nixpkgs',
  home_page='https://developer.android.com/tools',
  license='LicenseRef-nixos-unfree',
)
