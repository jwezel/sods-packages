# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs fetches the scalafix runtime classpath from Maven Central with
# coursier (binaryBytecode, no source build).  Pin each resolved Maven
# artifact as an explicit origin so the jars can be assembled offline.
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

nix_scalafix_java_deps = package(
  name='scalafix-java-deps',
  version='0.12.0',
  sources=(
    origin(
      name='common_2.13-4.9.1.jar',
      sha256='223c3dc10561ffe4522bb29b2d5e93d2c3d12bbc81d896b6400a31a292e40ab3',
      url='https://repo1.maven.org/maven2/org/scalameta/common_2.13/4.9.1/common_2.13-4.9.1.jar',
    ),
    origin(
      name='commons-lang3-3.13.0.jar',
      sha256='82f528cf718c7a3c2f30fc5bc784e3c6a0a10b17605dadb9e16c82ede11e6064',
      url='https://repo1.maven.org/maven2/org/apache/commons/commons-lang3/3.13.0/commons-lang3-3.13.0.jar',
    ),
    origin(
      name='commons-text-1.11.0.jar',
      sha256='2acf30a070b19163d5a480eae411a281341e870020e3534c6d5d4c8472739e30',
      url='https://repo1.maven.org/maven2/org/apache/commons/commons-text/1.11.0/commons-text-1.11.0.jar',
    ),
    origin(
      name='config-1.4.1.jar',
      sha256='4c0aa7e223c75c8840c41fc183d4cd3118140a1ee503e3e08ce66ed2794c948f',
      url='https://repo1.maven.org/maven2/com/typesafe/config/1.4.1/config-1.4.1.jar',
    ),
    origin(
      name='diffutils-1.3.0.jar',
      sha256='61ba4dc49adca95243beaa0569adc2a23aedb5292ae78aa01186fa782ebdc5c2',
      url='https://repo1.maven.org/maven2/com/googlecode/java-diff-utils/diffutils/1.3.0/diffutils-1.3.0.jar',
    ),
    origin(
      name='fansi_2.13-0.4.0.jar',
      sha256='0eb11a2a905d608033ec1642b0a9f0d8444daa4ad465f684b50bdc7e7a41bf53',
      url='https://repo1.maven.org/maven2/com/lihaoyi/fansi_2.13/0.4.0/fansi_2.13-0.4.0.jar',
    ),
    origin(
      name='fastparse-v2_2.13-2.3.1.jar',
      sha256='8fca8597ad6d7c13c48009ee13bbe80c176b08ab12e68af54a50f7f69d8447c5',
      url='https://repo1.maven.org/maven2/org/scalameta/fastparse-v2_2.13/2.3.1/fastparse-v2_2.13-2.3.1.jar',
    ),
    origin(
      name='geny_2.13-0.6.5.jar',
      sha256='ca3857a3f95266e0d87e1a1f26c8592c53c12ac7203f911759415f6c8a43df7d',
      url='https://repo1.maven.org/maven2/com/lihaoyi/geny_2.13/0.6.5/geny_2.13-0.6.5.jar',
    ),
    origin(
      name='interface-1.0.19.jar',
      sha256='8f87ef51837a9e27465b563aae42fcd1dbbb5da1f5b0b693291401c4964ee1cd',
      url='https://repo1.maven.org/maven2/io/get-coursier/interface/1.0.19/interface-1.0.19.jar',
    ),
    origin(
      name='java-diff-utils-4.12.jar',
      sha256='9990a2039778f6b4cc94790141c2868864eacee0620c6c459451121a901cd5b5',
      url='https://repo1.maven.org/maven2/io/github/java-diff-utils/java-diff-utils/4.12/java-diff-utils-4.12.jar',
    ),
    origin(
      name='JavaEWAH-1.1.13.jar',
      sha256='4c0fda2b1d317750d7ea324e36c70b2bc48310c0aaae67b98df0915d696d7111',
      url='https://repo1.maven.org/maven2/com/googlecode/javaewah/JavaEWAH/1.1.13/JavaEWAH-1.1.13.jar',
    ),
    origin(
      name='jline-3.24.1.jar',
      sha256='bd0e64bc24b21a975d47f9d12d73119ab51dce7639f0b45889d89f6325679c6d',
      url='https://repo1.maven.org/maven2/org/jline/jline/3.24.1/jline-3.24.1.jar',
    ),
    origin(
      name='jna-5.13.0.jar',
      sha256='66d4f819a062a51a1d5627bffc23fac55d1677f0e0a1feba144aabdd670a64bb',
      url='https://repo1.maven.org/maven2/net/java/dev/jna/jna/5.13.0/jna-5.13.0.jar',
    ),
    origin(
      name='lenses_2.13-0.11.15.jar',
      sha256='cf85c64803b72d2663b352301d292220ecdb86755897eb57054cd734bc3a35e3',
      url='https://repo1.maven.org/maven2/com/thesamet/scalapb/lenses_2.13/0.11.15/lenses_2.13-0.11.15.jar',
    ),
    origin(
      name='metaconfig-core_2.13-0.12.0.jar',
      sha256='2c91199ae5b206afdd52538f8c4da67c1794bcce0b5b06cf25679db00cf32c19',
      url='https://repo1.maven.org/maven2/com/geirsson/metaconfig-core_2.13/0.12.0/metaconfig-core_2.13-0.12.0.jar',
    ),
    origin(
      name='metaconfig-pprint_2.13-0.12.0.jar',
      sha256='6d8b0b4279116c11d4f29443bd2a9411bedb3d86ccaf964599a9420f530ed062',
      url='https://repo1.maven.org/maven2/com/geirsson/metaconfig-pprint_2.13/0.12.0/metaconfig-pprint_2.13-0.12.0.jar',
    ),
    origin(
      name='metaconfig-typesafe-config_2.13-0.12.0.jar',
      sha256='b4c5dbf863dadde363d8bd24333ce1091fec94fc5b88efd04607a26f3eab61b8',
      url='https://repo1.maven.org/maven2/com/geirsson/metaconfig-typesafe-config_2.13/0.12.0/metaconfig-typesafe-config_2.13-0.12.0.jar',
    ),
    origin(
      name='nailgun-server-0.9.1.jar',
      sha256='4518faa6bf4bd26fccdc4d85e1625dc679381a08d56872d8ad12151dda9cef25',
      url='https://repo1.maven.org/maven2/com/martiansoftware/nailgun-server/0.9.1/nailgun-server-0.9.1.jar',
    ),
    origin(
      name='org.eclipse.jgit-5.13.3.202401111512-r.jar',
      sha256='dacb74c28b089bc378f8c2a1dcda5110c20f52124f5a020aef2684d70ef7f1bb',
      url='https://repo1.maven.org/maven2/org/eclipse/jgit/org.eclipse.jgit/5.13.3.202401111512-r/org.eclipse.jgit-5.13.3.202401111512-r.jar',
    ),
    origin(
      name='paiges-core_2.13-0.4.3.jar',
      sha256='4daa8b180b466634b66be040e1097c107981c0ba0b7c605e2f7c0b66ae1b99b5',
      url='https://repo1.maven.org/maven2/org/typelevel/paiges-core_2.13/0.4.3/paiges-core_2.13-0.4.3.jar',
    ),
    origin(
      name='parsers_2.13-4.9.1.jar',
      sha256='9240ab9c384572e1aa9cecef91b5a1276498a63b1d0794db7da72615aa0b44de',
      url='https://repo1.maven.org/maven2/org/scalameta/parsers_2.13/4.9.1/parsers_2.13-4.9.1.jar',
    ),
    origin(
      name='pprint_2.13-0.6.6.jar',
      sha256='c4f89810da70c3100b52458a85f8d520f54243e05047b98e829e2473f0092283',
      url='https://repo1.maven.org/maven2/com/lihaoyi/pprint_2.13/0.6.6/pprint_2.13-0.6.6.jar',
    ),
    origin(
      name='protobuf-java-3.19.6.jar',
      sha256='6a9a2dff91dcf71f85be71ae971f6164b5a631dcd34bff08f0618535ca44ad02',
      url='https://repo1.maven.org/maven2/com/google/protobuf/protobuf-java/3.19.6/protobuf-java-3.19.6.jar',
    ),
    origin(
      name='scala-collection-compat_2.13-2.11.0.jar',
      sha256='0c1108883b7b97851750e8932f9584346ccb23f1260c197f97295ac2e6c56cec',
      url='https://repo1.maven.org/maven2/org/scala-lang/modules/scala-collection-compat_2.13/2.11.0/scala-collection-compat_2.13-2.11.0.jar',
    ),
    origin(
      name='scala-compiler-2.13.13.jar',
      sha256='b5558245d07a530ce99e6845d53282dc46eb328d1973bce269dcc7980c0c8c71',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-compiler/2.13.13/scala-compiler-2.13.13.jar',
    ),
    origin(
      name='scala-java8-compat_2.13-1.0.2.jar',
      sha256='90d5b13656be93fb779b8d7c723efa2498a34af06273bb5204afb65f85a20c1b',
      url='https://repo1.maven.org/maven2/org/scala-lang/modules/scala-java8-compat_2.13/1.0.2/scala-java8-compat_2.13-1.0.2.jar',
    ),
    origin(
      name='scala-library-2.13.13.jar',
      sha256='b58b223f9b59f88d04c9dc9ec26f4b463e93e6f296de5663dbd710a7dfce2743',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-library/2.13.13/scala-library-2.13.13.jar',
    ),
    origin(
      name='scala-reflect-2.13.13.jar',
      sha256='8e7fa6fd2f9682035bfeae45160afa38ca67aec7dfc614146a758efdeb2ffafc',
      url='https://repo1.maven.org/maven2/org/scala-lang/scala-reflect/2.13.13/scala-reflect-2.13.13.jar',
    ),
    origin(
      name='scalafix-cli_2.13.13-0.12.0.jar',
      sha256='340175aff0e334ef6f757751fcbe1acc59a0298de19b4684c9235c59c0b10682',
      url='https://repo1.maven.org/maven2/ch/epfl/scala/scalafix-cli_2.13.13/0.12.0/scalafix-cli_2.13.13-0.12.0.jar',
    ),
    origin(
      name='scalafix-core_2.13-0.12.0.jar',
      sha256='70c1ca11926cb5d35a52cc1fa3bd0e2b935f756905c2b906b8d89b1185f396b9',
      url='https://repo1.maven.org/maven2/ch/epfl/scala/scalafix-core_2.13/0.12.0/scalafix-core_2.13-0.12.0.jar',
    ),
    origin(
      name='scalafix-interfaces-0.12.0.jar',
      sha256='ac743e468a072f8855d190857a7f4976b4e1fc72446348193c5ef55fa0bf8d9e',
      url='https://repo1.maven.org/maven2/ch/epfl/scala/scalafix-interfaces/0.12.0/scalafix-interfaces-0.12.0.jar',
    ),
    origin(
      name='scalafix-reflect_2.13.13-0.12.0.jar',
      sha256='3e3e536fcfda475053c98a192d8a0c7d61a4a467b16e800a1236e2d59e9c8c29',
      url='https://repo1.maven.org/maven2/ch/epfl/scala/scalafix-reflect_2.13.13/0.12.0/scalafix-reflect_2.13.13-0.12.0.jar',
    ),
    origin(
      name='scalafix-rules_2.13-0.12.0.jar',
      sha256='2889f739c54fb3a579f4cf69dbe4be45eb4ed9a95350191062205c48e39cba42',
      url='https://repo1.maven.org/maven2/ch/epfl/scala/scalafix-rules_2.13/0.12.0/scalafix-rules_2.13-0.12.0.jar',
    ),
    origin(
      name='scalameta_2.13-4.9.1.jar',
      sha256='9663e367f5b616d7d8c1a180602de56b5da2bd50888612a03e2427f9822f9f50',
      url='https://repo1.maven.org/maven2/org/scalameta/scalameta_2.13/4.9.1/scalameta_2.13-4.9.1.jar',
    ),
    origin(
      name='scalap-2.13.13.jar',
      sha256='b8ea34fd1f8d261d43002ae92f9d323f0441c1c9385f6606848c59eb9505a15d',
      url='https://repo1.maven.org/maven2/org/scala-lang/scalap/2.13.13/scalap-2.13.13.jar',
    ),
    origin(
      name='scalapb-runtime_2.13-0.11.15.jar',
      sha256='7a5e7b4c6945d76bb05eb05905fe99b1fc6b58db3cc632d81ea7fb3879efbb77',
      url='https://repo1.maven.org/maven2/com/thesamet/scalapb/scalapb-runtime_2.13/0.11.15/scalapb-runtime_2.13-0.11.15.jar',
    ),
    origin(
      name='semanticdb-scalac-core_2.13.13-4.9.1.jar',
      sha256='f99b613df585d1f4e359fa8311a784cb51452558e6ded6f875f97ca570179f5c',
      url='https://repo1.maven.org/maven2/org/scalameta/semanticdb-scalac-core_2.13.13/4.9.1/semanticdb-scalac-core_2.13.13-4.9.1.jar',
    ),
    origin(
      name='slf4j-api-1.7.36.jar',
      sha256='d3ef575e3e4979678dc01bf1dcce51021493b4d11fb7f1be8ad982877c16a1c0',
      url='https://repo1.maven.org/maven2/org/slf4j/slf4j-api/1.7.36/slf4j-api-1.7.36.jar',
    ),
    origin(
      name='sourcecode_2.13-0.3.1.jar',
      sha256='0e663be9a6c81e9515bdd07c04831397e38ea648a211e85ad005300fe840a03d',
      url='https://repo1.maven.org/maven2/com/lihaoyi/sourcecode_2.13/0.3.1/sourcecode_2.13-0.3.1.jar',
    ),
    origin(
      name='trees_2.13-4.9.1.jar',
      sha256='d3a86bd56296d39fdf915c5f07629f60261852bd8127e11bef800e3b0c9d3e9e',
      url='https://repo1.maven.org/maven2/org/scalameta/trees_2.13/4.9.1/trees_2.13-4.9.1.jar',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Java runtime dependencies for scalafix',
  home_page='https://scalacenter.github.io/scalafix/',
  license='BSD-3-Clause',
)
