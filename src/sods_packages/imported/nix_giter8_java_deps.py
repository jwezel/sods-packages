# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches the giter8 runtime classpath from Maven Central with coursier
# (binaryBytecode, no source build).  Pin each resolved Maven artifact as an
# explicit origin so the jars can be assembled offline.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/share/java"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  cp "$path" "$out/share/java/$name"
done <<SOURCES
$SODS_SOURCES
SOURCES'''
  )
)

nix_giter8_java_deps = package(
  name='giter8-java-deps',
  version='0.18.0',
  sources=(
    origin(
      name='JavaEWAH-1.1.13.jar',
      sha256='4c0fda2b1d317750d7ea324e36c70b2bc48310c0aaae67b98df0915d696d7111',
      url='https://repo1.maven.org/maven2/com/googlecode/javaewah/JavaEWAH/1.1.13/JavaEWAH-1.1.13.jar',
    ),
    origin(
      name='ST4-4.3.4.jar',
      sha256='f927ac384c46d749f8b5ec68972a53aed21e00313509299616edb73bfa15ff33',
      url='https://repo1.maven.org/maven2/org/antlr/ST4/4.3.4/ST4-4.3.4.jar',
    ),
    origin(
      name='aircompressor-0.27.jar',
      sha256='fdbef3137a28f63bb0cb93487803080ede746a4ec3d421e36c6f0c305c35e5e4',
      url='https://repo1.maven.org/maven2/io/airlift/aircompressor/0.27/aircompressor-0.27.jar',
    ),
    origin(
      name='antlr-runtime-3.5.3.jar',
      sha256='68bf9f5a33dfcb34033495c587e6236bef4e37aa6612919f5b1e843b90669fb9',
      url='https://repo1.maven.org/maven2/org/antlr/antlr-runtime/3.5.3/antlr-runtime-3.5.3.jar',
    ),
    origin(
      name='commons-io-2.20.0.jar',
      sha256='df90bba0fe3cb586b7f164e78fe8f8f4da3f2dd5c27fa645f888100ccc25dd72',
      url='https://repo1.maven.org/maven2/commons-io/commons-io/2.20.0/commons-io-2.20.0.jar',
    ),
    origin(
      name='eddsa-0.3.0.jar',
      sha256='4dda1120db856640dbec04140ed23242215a075fe127bdefa0dcfa29fb31267d',
      url='https://repo1.maven.org/maven2/net/i2p/crypto/eddsa/0.3.0/eddsa-0.3.0.jar',
    ),
    origin(
      name='giter8-cli-git_2.13-0.18.0.jar',
      sha256='67485f7c730ba5ab8443ca3c6037a410e368cfce69c614831fbd44beabe4bf8f',
      url='https://repo1.maven.org/maven2/org/foundweekends/giter8/giter8-cli-git_2.13/0.18.0/giter8-cli-git_2.13-0.18.0.jar',
    ),
    origin(
      name='giter8-lib_2.13-0.18.0.jar',
      sha256='f845249aa79192df6af40278efc6501ee0a1050851320819be4d5cfaf300b7a4',
      url='https://repo1.maven.org/maven2/org/foundweekends/giter8/giter8-lib_2.13/0.18.0/giter8-lib_2.13-0.18.0.jar',
    ),
    origin(
      name='giter8_2.13-0.18.0.jar',
      sha256='e6c05733f8d8821ebf525f50ad96c545491d088d3fade5c4a6616854cb95a3c5',
      url='https://repo1.maven.org/maven2/org/foundweekends/giter8/giter8_2.13/0.18.0/giter8_2.13-0.18.0.jar',
    ),
    origin(
      name='javax.inject-1.jar',
      sha256='91c77044a50c481636c32d916fd89c9118a72195390452c81065080f957de7ff',
      url='https://repo1.maven.org/maven2/javax/inject/javax.inject/1/javax.inject-1.jar',
    ),
    origin(
      name='jcl-over-slf4j-1.7.30.jar',
      sha256='71e9ee37b9e4eb7802a2acc5f41728a4cf3915e7483d798db3b4ff2ec8847c50',
      url='https://repo1.maven.org/maven2/org/slf4j/jcl-over-slf4j/1.7.30/jcl-over-slf4j-1.7.30.jar',
    ),
    origin(
      name='launcher-interface-1.5.1.jar',
      sha256='fa80e0625ca0aec2300a67e1010b995fa465059895241ef59371c946d93e18f1',
      url='https://repo1.maven.org/maven2/org/scala-sbt/launcher-interface/1.5.1/launcher-interface-1.5.1.jar',
    ),
    origin(
      name='org.eclipse.jgit-5.13.3.202401111512-r.jar',
      sha256='dacb74c28b089bc378f8c2a1dcda5110c20f52124f5a020aef2684d70ef7f1bb',
      url='https://repo1.maven.org/maven2/org/eclipse/jgit/org.eclipse.jgit/5.13.3.202401111512-r/org.eclipse.jgit-5.13.3.202401111512-r.jar',
    ),
    origin(
      name='org.eclipse.jgit.ssh.apache-5.13.3.202401111512-r.jar',
      sha256='b89de5f791712efb07cf22be871de65b22645be5296233b6cadbcc6f2cd8eb4d',
      url='https://repo1.maven.org/maven2/org/eclipse/jgit/org.eclipse.jgit.ssh.apache/5.13.3.202401111512-r/org.eclipse.jgit.ssh.apache-5.13.3.202401111512-r.jar',
    ),
    origin(
      name='plexus-archiver-4.10.1.jar',
      sha256='aa2e86f8b0bdda9b0e1a6f2d764f7baa5c7502bb96298f778c2fee8ca7ebd5fb',
      url='https://repo1.maven.org/maven2/org/codehaus/plexus/plexus-archiver/4.10.1/plexus-archiver-4.10.1.jar',
    ),
    origin(
      name='plexus-io-3.5.1.jar',
      sha256='30c29c1fe7552d606728d3724c2aafcc577d738fe71cd17194a8b957adb34856',
      url='https://repo1.maven.org/maven2/org/codehaus/plexus/plexus-io/3.5.1/plexus-io-3.5.1.jar',
    ),
    origin(
      name='plexus-utils-4.0.2.jar',
      sha256='8957274e75fe2c278b1428dd16a0daeee1dd38152cb6eff816177ac28fccb697',
      url='https://repo1.maven.org/maven2/org/codehaus/plexus/plexus-utils/4.0.2/plexus-utils-4.0.2.jar',
    ),
    origin(
      name='scala-library-2.13.16.jar',
      sha256='1ebb2b6f9e4eb4022497c19b1e1e825019c08514f962aaac197145f88ed730f1',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-library/2.13.16/scala-library-2.13.16.jar',
    ),
    origin(
      name='scala-parser-combinators_2.13-1.1.2.jar',
      sha256='5c285b72e6dc0a98e99ae0a1ceeb4027dab9adfa441844046bd3f19e0efdcb54',
      url='https://repo1.maven.org/maven2/org/scala-lang/modules/scala-parser-combinators_2.13/1.1.2/scala-parser-combinators_2.13-1.1.2.jar',
    ),
    origin(
      name='scala-xml_2.13-2.1.0.jar',
      sha256='d122cbf93115ee714570de6a9c18e53001fedb474911d4cb5091758ee51f053a',
      url='https://repo1.maven.org/maven2/org/scala-lang/modules/scala-xml_2.13/2.1.0/scala-xml_2.13-2.1.0.jar',
    ),
    origin(
      name='scopt_2.13-4.1.0.jar',
      sha256='2e5037bda974630b046794274e344273919abf4727acfcd86352617dce68f82b',
      url='https://repo1.maven.org/maven2/com/github/scopt/scopt_2.13/4.1.0/scopt_2.13-4.1.0.jar',
    ),
    origin(
      name='slf4j-api-1.7.36.jar',
      sha256='d3ef575e3e4979678dc01bf1dcce51021493b4d11fb7f1be8ad982877c16a1c0',
      url='https://repo1.maven.org/maven2/org/slf4j/slf4j-api/1.7.36/slf4j-api-1.7.36.jar',
    ),
    origin(
      name='slf4j-simple-1.7.36.jar',
      sha256='2f39bed943d624dfa8f4102d0571283a10870b6aa36f197a8a506f147010c10f',
      url='https://repo1.maven.org/maven2/org/slf4j/slf4j-simple/1.7.36/slf4j-simple-1.7.36.jar',
    ),
    origin(
      name='sshd-osgi-2.7.0.jar',
      sha256='17195d9df825d8c04286df1e2184f1e830bd8e9b5b7f788cb567eb3de65275d5',
      url='https://repo1.maven.org/maven2/org/apache/sshd/sshd-osgi/2.7.0/sshd-osgi-2.7.0.jar',
    ),
    origin(
      name='zstd-jni-1.5.7-4.jar',
      sha256='e7f064bf1eab83fa785cf587f657f09649e3b0af6f27caa5382416953b5a35f8',
      url='https://repo1.maven.org/maven2/com/github/luben/zstd-jni/1.5.7-4/zstd-jni-1.5.7-4.jar',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Java runtime dependencies for giter8',
  home_page='https://www.foundweekends.org/giter8/',
  license='Apache-2.0',
)
