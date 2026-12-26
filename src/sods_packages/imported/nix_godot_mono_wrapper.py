# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds godot-mono-wrapper by rebuilding Godot and its .NET
# assemblies from source, pulling in a 960-package dependency graph.  Use the
# official upstream Linux x86_64 mono editor release archive instead: it ships
# the editor binary and the complete GodotSharp/.NET toolchain together.
_INSTALL = Shell(
  Text(
    r'''set -eu
work="$TMPDIR/godot-unpack"
rm -rf "$work"
mkdir -p "$work"
python3 - "$src" "$work" <<'PY'
import sys
import zipfile

zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])
PY
root="$work/Godot_v4.8-stable_mono_linux_x86_64"
bin="$root/Godot_v4.8-stable_mono_linux.x86_64"
mkdir -p "$out/bin" "$out/libexec" "$out/share/nuget"
cp -a "$bin" "$out/libexec/"
chmod 755 "$out/libexec/Godot_v4.8-stable_mono_linux.x86_64"
cp -a "$root/GodotSharp" "$out/libexec/"
cp -a "$root/GodotSharp/Tools/nupkgs" "$out/share/nuget/source"
cd "$out/bin"
ln -s ../libexec/Godot_v4.8-stable_mono_linux.x86_64 godot4.8-mono
ln -s godot4.8-mono godot4-mono
ln -s godot4-mono godot-mono'''
  )
)

nix_godot_mono_wrapper = package(
  name='godot-mono-wrapper',
  version='4.8-stable',
  source=origin(
    name='Godot_v4.8-stable_mono_linux_x86_64.zip',
    sha256='sha256-9HC9pzfKgsRgSbipSIb1YkJlKz1l49rkBgajSlPWAyQ=',
    url='https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_mono_linux_x86_64.zip',
  ),
  build_system=gnu_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Free and Open Source 2D and 3D game engine (mono build)',
  home_page='https://godotengine.org',
  license='MIT',
)
