# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs packages Aeron as a wrapper around the prebuilt Java artifacts from
# Maven Central; there is no source checkout.  Fetch the same two jars as
# sources and recreate the jar links and launcher scripts.
_INSTALL = Shell(
  Text(
    r'''mkdir -p "$out/share/java" "$out/bin"
cp "$src" "$out/share/java/aeron-all.jar"
samples=
while IFS='=' read -r source_name source_path; do
  case "$source_name" in
    aeron-samples-*.jar) samples=$source_path ;;
  esac
done <<EOF
${SODS_SOURCES:-}
EOF
if [ -z "$samples" ]; then
  echo "aeron: missing aeron-samples jar source" >&2
  exit 1
fi
cp "$samples" "$out/share/java/aeron-samples.jar"
for spec in \
  "aeron-media-driver:io.aeron.driver.MediaDriver" \
  "aeron-stat:io.aeron.samples.AeronStat" \
  "aeron-archiving-media-driver:io.aeron.archive.ArchivingMediaDriver" \
  "aeron-archive-tool:io.aeron.archive.ArchiveTool" \
  "aeron-logging-agent:io.aeron.agent.DynamicLoggingAgent" \
  "aeron-clustered-media-driver:io.aeron.cluster.ClusteredMediaDriver" \
  "aeron-cluster-tool:io.aeron.cluster.ClusterTool"; do
  name=${spec%%:*}
  main=${spec#*:}
  {
    printf '#!/bin/sh\n'
    printf 'exec java --add-opens java.base/sun.nio.ch=ALL-UNNAMED -cp "%s/share/java/aeron-all.jar" %s "$@"\n' "$out" "$main"
  } > "$out/bin/$name"
  chmod 755 "$out/bin/$name"
done'''
  )
)

nix_aeron = package(
  name='aeron',
  version='1.50.2',
  source=origin(
    name='aeron-all-1.50.2.jar',
    sha256='01735ymnjzzpibc27wfxgw1lzzpjka3lam9fc4ikgg6bnx8kfzpq',
    url=(
      'https://repo1.maven.org/maven2/io/aeron/aeron-all/1.50.2/'
      'aeron-all-1.50.2.jar'
    ),
  ),
  sources=(
    origin(
      name='aeron-samples-1.50.2.jar',
      sha256='1g66z4j6ym8yax4ic2hgnzzlyalhswvny70mq5pc67gwldpknzcs',
      url=(
        'https://repo1.maven.org/maven2/io/aeron/aeron-samples/1.50.2/'
        'aeron-samples-1.50.2.jar'
      ),
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Low-latency messaging library',
  home_page='https://aeron.io/',
  license='Apache-2.0',
)
