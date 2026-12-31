# Manual SODS package built from the Nixpkgs vapoursynth-editor recipe.
#
# Nixpkgs exposes ``vapoursynth-editor`` as a runCommand wrapper around a local
# ``unwrapped`` qmake build, so the importer sees no source metadata for the
# attribute.  Build the editor directly from the upstream release the recipe
# fetches.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import gnu_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_qt5compat import nix_qt5compat
from sods_packages.imported.nix_qtbase_6_12_1 import nix_qtbase_6_12_1
from sods_packages.imported.nix_qtwebsockets import nix_qtwebsockets
from sods_packages.imported.nix_vapoursynth import nix_vapoursynth

_ENVIRONMENT = Shell(
  Text(
    r'''for entry in ${SODS_INPUTS:-}; do
  prefix=${entry#*=}
  [ -n "$prefix" ] || continue
  for directory in lib/pkgconfig lib/x86_64-linux-gnu/pkgconfig share/pkgconfig; do
    if [ -d "$prefix/$directory" ]; then
      PKG_CONFIG_PATH=${PKG_CONFIG_PATH:+$PKG_CONFIG_PATH:}$prefix/$directory
    fi
  done
  for directory in lib lib64; do
    if [ -d "$prefix/$directory" ]; then
      if [ ! -e "$prefix/$directory/libc.so.6" ]; then
        LD_LIBRARY_PATH=${LD_LIBRARY_PATH:+$LD_LIBRARY_PATH:}$prefix/$directory
      fi
      LIBRARY_PATH=${LIBRARY_PATH:+$LIBRARY_PATH:}$prefix/$directory
    fi
  done
  if [ -d "$prefix/include" ]; then
    CPATH=${CPATH:+$CPATH:}$prefix/include
  fi
done
vapoursynth=$(printf '%s\n' "${SODS_INPUTS:-}" |
  sed -n 's/^vapoursynth=//p' | head -n 1)
if [ -n "$vapoursynth" ] && [ -d "$vapoursynth/include/vapoursynth" ]; then
  CPATH=${CPATH:+$CPATH:}$vapoursynth/include/vapoursynth
fi
export CPATH LD_LIBRARY_PATH LIBRARY_PATH PKG_CONFIG_PATH'''
  )
)

# Qt 6 installs each module into its own prefix.  Merge every input prefix
# that carries a mkspecs directory into a temporary Qt prefix, copy the qmake
# binary into it and point qt.conf at it, matching Nixpkgs' qt6.env wrapper.
_CONFIGURE = Shell(
  Text(
    r'''qtbase=
merge_tree() {
  local src=$1
  local dest=$2
  local entry name
  [ -d "$src" ] || return 0
  mkdir -p "$dest"
  for entry in "$src"/*; do
    [ -e "$entry" ] || [ -L "$entry" ] || continue
    name=${entry##*/}
    if [ -d "$entry" ] && [ ! -L "$entry" ]; then
      merge_tree "$entry" "$dest/$name"
    else
      rm -f "$dest/$name"
      ln -s "$entry" "$dest/$name"
    fi
  done
}
qt_env=$NIX_BUILD_TOP/qt-env
rm -rf "$qt_env"
mkdir -p "$qt_env/bin"
for entry in ${SODS_INPUTS:-}; do
  prefix=${entry#*=}
  [ -n "$prefix" ] || continue
  if [ -z "$qtbase" ]; then
    if [ -x "$prefix/bin/qmake6" ]; then
      qtbase=$prefix
      qmake_name=qmake6
    elif [ -x "$prefix/bin/qmake" ]; then
      qtbase=$prefix
      qmake_name=qmake
    fi
  fi
  if [ -d "$prefix/mkspecs" ]; then
    for subdirectory in bin lib include mkspecs libexec share; do
      if [ -d "$prefix/$subdirectory" ]; then
        merge_tree "$prefix/$subdirectory" "$qt_env/$subdirectory"
      fi
    done
  fi
done
if [ -z "$qtbase" ]; then
  echo "vapoursynth-editor: qmake not found in inputs" >&2
  exit 1
fi
rm -f "$qt_env/bin/qmake" "$qt_env/bin/qmake6"
cp "$qtbase/bin/$qmake_name" "$qt_env/bin/qmake"
ln -s qmake "$qt_env/bin/qmake6"
cat > "$qt_env/bin/qt.conf" <<EOF
[Paths]
Prefix = $qt_env
EOF
export PATH="$qt_env/bin:$PATH"
export QT_ADDITIONAL_PACKAGES_PREFIX_PATH="$qt_env"
export QT_PLUGIN_PATH="$qt_env/lib/qt-6/plugins"
cd pro
for project in vsedit vsedit-previewer vsedit-job-server \
  vsedit-job-server-watcher vsedit-encode; do
  (cd "$project" && "$qt_env/bin/qmake" -o Makefile "$project.pro" \
    CONFIG+=release PREFIX="$out") || exit 1
done'''
  )
)

_BUILD = Shell(
  Text(
    r'''# The subprojects share one generated object/moc directory, so they cannot
# run in parallel with each other; build each project sequentially.
for project in vsedit vsedit-previewer vsedit-job-server \
  vsedit-job-server-watcher vsedit-encode; do
  (cd "$project" && make -j"${SODS_JOBS:-1}") || exit 1
done'''
  )
)

_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/bin"
for binary in vsedit vsedit-previewer vsedit-encode \
  vsedit-job-server vsedit-job-server-watcher; do
  if [ -x "../build/release-64bit-gcc/$binary" ]; then
    cp "../build/release-64bit-gcc/$binary" "$out/bin/$binary"
  elif [ -x "../build/release-32bit-gcc/$binary" ]; then
    cp "../build/release-32bit-gcc/$binary" "$out/bin/$binary"
  fi
done
test -x "$out/bin/vsedit"'''
  )
)

nix_vapoursynth_editor = package(
  name='vapoursynth-editor',
  version='R19-mod-6.8',
  source=origin(
    name='source',
    sha256='1xj3fcz8in3ksd1j5051lyw135h7vcnfa9x98s99gcadlj2749vr',
    url=(
      'https://github.com/YomikoR/vapoursynth-editor/archive/'
      'refs/tags/R19-mod-6.8.tar.gz'
    ),
    recursive=True,
    directory=True,
  ),
  build_system=gnu_build_system,
  phases=Phases.of(
    Phase('unpack', gnu_build_system.phases.get('unpack').steps),
    Phase('configure', (_ENVIRONMENT, _CONFIGURE)),
    Phase('build', (_BUILD,)),
    Phase('install', (_INSTALL,)),
  ),
  inputs=(
    nix_qtbase_6_12_1,
    nix_qtwebsockets,
    nix_qt5compat,
    nix_vapoursynth,
    *nix_qtbase_6_12_1.inputs,
    *nix_qtwebsockets.inputs,
    *nix_qt5compat.inputs,
    *nix_vapoursynth.inputs,
  ),
  impure_host_toolchain=True,
  synopsis='Cross-platform editor for VapourSynth scripts',
  home_page='https://github.com/YomikoR/VapourSynth-Editor',
  license='MIT',
)
