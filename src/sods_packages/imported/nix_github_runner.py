# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds github-runner from source with buildDotnetModule and a
# 353-package NuGet graph, above the importer's dependency limit.  Upstream
# publishes the same release as a self-contained linux-x64 tarball that
# bundles the .NET runtime and Node.js runtimes.  The runner writes its state
# (``.env``, ``_diag``, ``.runner``) next to its binaries, so the wrappers
# materialize a writable copy under RUNNER_ROOT on first use.
_INSTALL = Shell(
  Text(
    r'''set -eu
root="$out/lib/github-runner"
mkdir -p "$root" "$out/bin"
tar xf "$src" -C "$root"
chmod -R u+w "$root"
write_wrapper() {
  name=$1
  target=$2
  cat > "$out/bin/$name" <<EOF
#!/bin/sh
set -eu
root="\${RUNNER_ROOT:-\$HOME/.github-runner}"
if [ ! -x "\$root/bin/Runner.Listener" ]; then
  mkdir -p "\$root"
  cp -a "$out/lib/github-runner/." "\$root/"
  chmod -R u+w "\$root"
fi
exec "\$root/$target" "\$@"
EOF
  chmod 755 "$out/bin/$name"
}
write_wrapper config.sh config.sh
write_wrapper run.sh run.sh
write_wrapper runsvc.sh bin/runsvc.sh
write_wrapper Runner.Listener bin/Runner.Listener
write_wrapper Runner.PluginHost bin/Runner.PluginHost
write_wrapper Runner.Worker bin/Runner.Worker
ln -sr "$root/env.sh" "$out/bin/env.sh"
test -x "$root/bin/Runner.Listener"'''
  )
)

nix_github_runner = package(
  name='github-runner',
  version='2.338.2',
  source=origin(
    name='actions-runner-linux-x64-2.338.2.tar.gz',
    sha256='sha256-uuvyBDB7rGGTSAhScy8Kuirpe2xVl8JE9NVVg5AUfEA=',
    url=(
      'https://github.com/actions/runner/releases/download/'
      'v2.338.2/actions-runner-linux-x64-2.338.2.tar.gz'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Self-hosted runner for GitHub Actions',
  home_page='https://github.com/actions/runner',
  license='MIT',
)
