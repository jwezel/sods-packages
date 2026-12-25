# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs defines devmode with writeShellApplication: a source-less shell
# launcher generated from inline text that runs parallel, watchexec and
# live-server around a simple rebuild-and-reload loop.  Recreate the same
# scripts under $out/bin instead of importing the source-less derivation.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"

cat > "$out/bin/error-page" <<'SCRIPT'
#!/bin/sh
set -eu
PATH="$(dirname "$0"):${PATH:-}"
rm -rf "${serve:?}"
mkdir -p "$(dirname "${error_page_absolute:?}")"

cat > "${error_page_absolute:?}" << EOF
<!DOCTYPE html>
<html>
<head>
<style>
  @media (prefers-color-scheme: dark) {
    :root { filter: invert(100%); }
  }
</style>
</head>
<body/><pre/>building...
EOF
SCRIPT
chmod 755 "$out/bin/error-page"

cat > "$out/bin/build-and-link" <<'SCRIPT'
#!/bin/sh
set -eu
PATH="$(dirname "$0"):${PATH:-}"
error-page

set +e
2>&1 nix-build --out-link "${staging:?}" | tee -a "${error_page_absolute:?}"
exit_status=$?
set -e

if [ $exit_status -eq 0 ]; then
  rm -rf "${serve:?}"
  mv "${staging:?}" "${serve:?}"
fi
SCRIPT
chmod 755 "$out/bin/build-and-link"

cat > "$out/bin/watcher" <<'SCRIPT'
#!/bin/sh
set -eu
PATH="$(dirname "$0"):${PATH:-}"
watchexec \
  --shell=none \
  --restart \
  build-and-link
SCRIPT
chmod 755 "$out/bin/watcher"

cat > "$out/bin/server" <<'SCRIPT'
#!/bin/sh
set -eu
live-server \
  --host=127.0.0.1 \
  --open=/index.html \
  "${serve:?}"
SCRIPT
chmod 755 "$out/bin/server"

cat > "$out/bin/devmode" <<'SCRIPT'
#!/bin/sh
set -eu
PATH="$(dirname "$0"):${PATH:-}"
export PATH

handle_exit() {
  rm -rf "$tmpdir"
}

tmpdir="$(mktemp -d)"
trap handle_exit EXIT

export serve="$tmpdir/serve"
export staging="$tmpdir/staging"
export error_page_absolute="$serve/index.html"

error-page

parallel \
  --will-cite \
  --line-buffer \
  --tagstr '{/}' \
  ::: \
  watcher \
  server
SCRIPT
chmod 755 "$out/bin/devmode"'''
  )
)

nix_devmode = package(
  name='devmode',
  version='0',
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Rebuild on change and live reload in the browser',
  needs_source_dir=False,
)
