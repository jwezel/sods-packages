# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Every module in the build list needs its go.mod, and only modules that
# provide packages imported by the binary need their zip.  SODS feeds these
# into a file:// GOPROXY so ``go build`` runs offline.
_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$TMPDIR"
cat > "$TMPDIR/go-sources" <<'EOF'
go-mod-000.mod github.com/!jack!mordaunt/icns/@v/v1.0.0.mod
go-mod-001.zip github.com/!jack!mordaunt/icns/@v/v1.0.0.zip
go-mod-002.mod github.com/!kodeworks/golang-image-ico/@v/v0.0.0-20141118225523-73f0f4cfade9.mod
go-mod-003.zip github.com/!kodeworks/golang-image-ico/@v/v0.0.0-20141118225523-73f0f4cfade9.zip
go-mod-004.mod github.com/cpuguy83/go-md2man/v2/@v/v2.0.2.mod
go-mod-005.mod github.com/davecgh/go-spew/@v/v1.1.0.mod
go-mod-006.mod github.com/davecgh/go-spew/@v/v1.1.1.mod
go-mod-007.zip github.com/davecgh/go-spew/@v/v1.1.1.zip
go-mod-008.mod github.com/google/go-cmp/@v/v0.5.2.mod
go-mod-009.zip github.com/google/go-cmp/@v/v0.5.2.zip
go-mod-010.mod github.com/google/go-github/@v/v17.0.0+incompatible.mod
go-mod-011.zip github.com/google/go-github/@v/v17.0.0+incompatible.zip
go-mod-012.mod github.com/google/go-querystring/@v/v1.1.0.mod
go-mod-013.zip github.com/google/go-querystring/@v/v1.1.0.zip
go-mod-014.mod github.com/google/uuid/@v/v1.3.0.mod
go-mod-015.zip github.com/google/uuid/@v/v1.3.0.zip
go-mod-016.mod github.com/hashicorp/go-version/@v/v1.6.0.mod
go-mod-017.zip github.com/hashicorp/go-version/@v/v1.6.0.zip
go-mod-018.mod github.com/inconshreveable/mousetrap/@v/v1.0.0.mod
go-mod-019.zip github.com/inconshreveable/mousetrap/@v/v1.0.0.zip
go-mod-020.mod github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod
go-mod-021.zip github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip
go-mod-022.mod github.com/nfnt/resize/@v/v0.0.0-20180221191011-83c6a9932646.mod
go-mod-023.zip github.com/nfnt/resize/@v/v0.0.0-20180221191011-83c6a9932646.zip
go-mod-024.mod github.com/otiai10/copy/@v/v1.7.0.mod
go-mod-025.zip github.com/otiai10/copy/@v/v1.7.0.zip
go-mod-026.mod github.com/otiai10/curr/@v/v0.0.0-20150429015615-9b4961190c95.mod
go-mod-027.mod github.com/otiai10/curr/@v/v1.0.0.mod
go-mod-028.mod github.com/otiai10/mint/@v/v1.3.0.mod
go-mod-029.mod github.com/otiai10/mint/@v/v1.3.3.mod
go-mod-030.zip github.com/otiai10/mint/@v/v1.3.3.zip
go-mod-031.mod github.com/pkg/errors/@v/v0.9.1.mod
go-mod-032.zip github.com/pkg/errors/@v/v0.9.1.zip
go-mod-033.mod github.com/pmezard/go-difflib/@v/v1.0.0.mod
go-mod-034.zip github.com/pmezard/go-difflib/@v/v1.0.0.zip
go-mod-035.mod github.com/russross/blackfriday/v2/@v/v2.1.0.mod
go-mod-036.mod github.com/spf13/cobra/@v/v1.5.0.mod
go-mod-037.zip github.com/spf13/cobra/@v/v1.5.0.zip
go-mod-038.mod github.com/spf13/pflag/@v/v1.0.5.mod
go-mod-039.zip github.com/spf13/pflag/@v/v1.0.5.zip
go-mod-040.mod github.com/stretchr/objx/@v/v0.1.0.mod
go-mod-041.mod github.com/stretchr/objx/@v/v0.4.0.mod
go-mod-042.mod github.com/stretchr/testify/@v/v1.7.1.mod
go-mod-043.mod github.com/stretchr/testify/@v/v1.8.0.mod
go-mod-044.zip github.com/stretchr/testify/@v/v1.8.0.zip
go-mod-045.mod github.com/tcnksm/go-latest/@v/v0.0.0-20170313132115-e3007ae9052e.mod
go-mod-046.zip github.com/tcnksm/go-latest/@v/v0.0.0-20170313132115-e3007ae9052e.zip
go-mod-047.mod golang.org/x/mod/@v/v0.5.1.mod
go-mod-048.zip golang.org/x/mod/@v/v0.5.1.zip
go-mod-049.mod golang.org/x/net/@v/v0.0.0-20220708220712-1185a9018129.mod
go-mod-050.zip golang.org/x/net/@v/v0.0.0-20220708220712-1185a9018129.zip
go-mod-051.mod golang.org/x/sys/@v/v0.0.0-20220520151302-bc2c85ada10a.mod
go-mod-052.zip golang.org/x/sys/@v/v0.0.0-20220520151302-bc2c85ada10a.zip
go-mod-053.mod golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod
go-mod-054.zip golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.zip
go-mod-055.mod gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod
go-mod-056.zip gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.zip
go-mod-057.mod gopkg.in/yaml.v2/@v/v2.4.0.mod
go-mod-058.zip gopkg.in/yaml.v2/@v/v2.4.0.zip
go-mod-059.mod gopkg.in/yaml.v3/@v/v3.0.0-20200313102051-9f266ea9e77c.mod
go-mod-060.mod gopkg.in/yaml.v3/@v/v3.0.1.mod
go-mod-061.zip gopkg.in/yaml.v3/@v/v3.0.1.zip
EOF
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  dest=$(sed -n "s|^$name ||p" "$TMPDIR/go-sources")
  [ -n "$dest" ] || continue
  mkdir -p "$out/$(dirname "$dest")"
  cp "$path" "$out/$dest"
done <<SOURCES
$SODS_SOURCES
SOURCES'''
  )
)

nix_hover_go_modules = package(
  name='hover-go-modules',
  version='0.47.2',
  sources=(
    origin(
      name='go-mod-000.mod',
      sha256='3229ab7ab25e2908dec9ef16a1bce57b37d986991b42f1711f7a6cae13d40610',
      url='https://proxy.golang.org/github.com/!jack!mordaunt/icns/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-001.zip',
      sha256='d583f844ed39ec75abacd6188ee694ed488bd5ac5a2e280ac2d015bec09a8060',
      url='https://proxy.golang.org/github.com/!jack!mordaunt/icns/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-002.mod',
      sha256='accf7cbd335a251c75393e1f1c8afb5a787a5c89a36f24e2e9ef1e2a780b61a2',
      url='https://proxy.golang.org/github.com/!kodeworks/golang-image-ico/@v/v0.0.0-20141118225523-73f0f4cfade9.mod',
    ),
    origin(
      name='go-mod-003.zip',
      sha256='1d677069e35c4a3e4f290e68c6e2391f6237aee9ce3f39448ed09a2ddab274b0',
      url='https://proxy.golang.org/github.com/!kodeworks/golang-image-ico/@v/v0.0.0-20141118225523-73f0f4cfade9.zip',
    ),
    origin(
      name='go-mod-004.mod',
      sha256='14c3afa2ef623555c1b4834d1f88b14df77549afee85e5750c19102465b78aba',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/v2/@v/v2.0.2.mod',
    ),
    origin(
      name='go-mod-005.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-006.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-007.zip',
      sha256='6b44a843951f371b7010c754ecc3cabefe815d5ced1c5b9409fb2d697e8a890d',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.zip',
    ),
    origin(
      name='go-mod-008.mod',
      sha256='4036ab5636aa42bd313296cd3bfcb4c88912760c56a9e6655ae422d8767c80da',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.5.2.mod',
    ),
    origin(
      name='go-mod-009.zip',
      sha256='a5be30d7a61c98a852cc75f495e58d23bad0e4ed644f5c9d02d8b75c9cf25c71',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.5.2.zip',
    ),
    origin(
      name='go-mod-010.mod',
      sha256='c93cacdc1fef660b833b7534d7dfc7e7644d52c2f1fb72e17b4b7886107d68c8',
      url='https://proxy.golang.org/github.com/google/go-github/@v/v17.0.0+incompatible.mod',
    ),
    origin(
      name='go-mod-011.zip',
      sha256='9831222a466bec73a21627e0c3525da9cadd969468e31d10ecae8580b0568d0e',
      url='https://proxy.golang.org/github.com/google/go-github/@v/v17.0.0+incompatible.zip',
    ),
    origin(
      name='go-mod-012.mod',
      sha256='788fceeedde0e64f169a38998343fad8afd360ec2e92fec0fe766641997e1ebf',
      url='https://proxy.golang.org/github.com/google/go-querystring/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-013.zip',
      sha256='a6aafc01f5602e6177928751074e325792a654e1d92f0e238b8e8739656dd72b',
      url='https://proxy.golang.org/github.com/google/go-querystring/@v/v1.1.0.zip',
    ),
    origin(
      name='go-mod-014.mod',
      sha256='73da47b6338b00a082fd451aa35a3273d3adc09b8e9bba98dab01091e402af6e',
      url='https://proxy.golang.org/github.com/google/uuid/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-015.zip',
      sha256='0a5fcc05ea492afeaca984a012485f6a15e2259b32f1206d6f36a88c88afc607',
      url='https://proxy.golang.org/github.com/google/uuid/@v/v1.3.0.zip',
    ),
    origin(
      name='go-mod-016.mod',
      sha256='eaae97e899a62e9c8e02ac5d173c3ab6834385fc18ef89b6dcbdf6986bab3ed1',
      url='https://proxy.golang.org/github.com/hashicorp/go-version/@v/v1.6.0.mod',
    ),
    origin(
      name='go-mod-017.zip',
      sha256='bf1d96bda50abf5e2d111bf99d220d978314907d815fd58f4bd4770dc7959b9e',
      url='https://proxy.golang.org/github.com/hashicorp/go-version/@v/v1.6.0.zip',
    ),
    origin(
      name='go-mod-018.mod',
      sha256='391daebc93b0df9bb89a89b14bfa60268d9eb9e27623ec415041abababdd005c',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-019.zip',
      sha256='c3fa0813e78f5cef10dc0e9912c43e68e06ff970a98e98c4050fe14dbbfd18c7',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-020.mod',
      sha256='de69a149abcfb6500389425af4a48d80203ceccd1d8c2511e3e4bdcc4837f265',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod',
    ),
    origin(
      name='go-mod-021.zip',
      sha256='d921c42a82279d0ee2b15068660e600897b4141826a9f9fb06998da3c0c9ab41',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip',
    ),
    origin(
      name='go-mod-022.mod',
      sha256='51285ffcc1c9d3262173bc1af60eb5316cfb8437303c5a60016b63be7f4f92d2',
      url='https://proxy.golang.org/github.com/nfnt/resize/@v/v0.0.0-20180221191011-83c6a9932646.mod',
    ),
    origin(
      name='go-mod-023.zip',
      sha256='b8e97cb14e5e5ef29d762d2dff890f6279a125990ddf9cb7ae5c4d2a015b109c',
      url='https://proxy.golang.org/github.com/nfnt/resize/@v/v0.0.0-20180221191011-83c6a9932646.zip',
    ),
    origin(
      name='go-mod-024.mod',
      sha256='e00825a1dfcdb51893a181e5522c9bd30713aac2b6558a4bbb89b0b47ccdb53e',
      url='https://proxy.golang.org/github.com/otiai10/copy/@v/v1.7.0.mod',
    ),
    origin(
      name='go-mod-025.zip',
      sha256='ce411506c3f2224399f6feaafbb23a5a3e415af0902ede2fac03d0dbc633220c',
      url='https://proxy.golang.org/github.com/otiai10/copy/@v/v1.7.0.zip',
    ),
    origin(
      name='go-mod-026.mod',
      sha256='f3e79141a73b9965c0ca5bf013b3a3ffe75fab19518964f4ca603add85bb3e51',
      url='https://proxy.golang.org/github.com/otiai10/curr/@v/v0.0.0-20150429015615-9b4961190c95.mod',
    ),
    origin(
      name='go-mod-027.mod',
      sha256='14bfa02c314796f82ba3376d3215e09f0a5aead183ef0acc56c49110a85b5a75',
      url='https://proxy.golang.org/github.com/otiai10/curr/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-028.mod',
      sha256='5a1ab5ce690ceac0a8c37b80889c289287d14cf629f9d02219f059d0221ba532',
      url='https://proxy.golang.org/github.com/otiai10/mint/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-029.mod',
      sha256='3c67e2a3ecc66be836fcf37697c8b90574664ecf807e2dec2f4fae3f632b2c6f',
      url='https://proxy.golang.org/github.com/otiai10/mint/@v/v1.3.3.mod',
    ),
    origin(
      name='go-mod-030.zip',
      sha256='5a3ec7a9b6a8d46c32871a38894b86121803bbab4303f86060eb93d4da48a1f6',
      url='https://proxy.golang.org/github.com/otiai10/mint/@v/v1.3.3.zip',
    ),
    origin(
      name='go-mod-031.mod',
      sha256='df28c6a823f181d76179697177c0c5943c6ffb38f3c10b2dc53be360ee7d4589',
      url='https://proxy.golang.org/github.com/pkg/errors/@v/v0.9.1.mod',
    ),
    origin(
      name='go-mod-032.zip',
      sha256='d4c36b8bcd0616290a3913215e0f53b931bd6e00670596f2960df1b44af2bd07',
      url='https://proxy.golang.org/github.com/pkg/errors/@v/v0.9.1.zip',
    ),
    origin(
      name='go-mod-033.mod',
      sha256='74b2e766eb215377864d587badf57e95521f692d2a7860b3c7759093f9c9bec2',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-034.zip',
      sha256='de04cecc1a4b8d53e4357051026794bcbc54f2e6a260cfac508ce69d5d6457a0',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-035.mod',
      sha256='c39547cce6e866e8cfa395d2937bce30801cd07f0b901c2133248f1fba12f58d',
      url='https://proxy.golang.org/github.com/russross/blackfriday/v2/@v/v2.1.0.mod',
    ),
    origin(
      name='go-mod-036.mod',
      sha256='e2c3b823ac977bc57e6ca68fa5b1923e2b784e0188d9d58f3f1310cb68a5a65b',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.5.0.mod',
    ),
    origin(
      name='go-mod-037.zip',
      sha256='3b0a43f96d85d4370b6ed69e61b0871b4f2dddf77e92597eb964703560ccee92',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.5.0.zip',
    ),
    origin(
      name='go-mod-038.mod',
      sha256='16c6dfc0eb58eb3c9113ce197d460c6725c647e4688ac26d31c8ed69f1ebbc68',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.5.mod',
    ),
    origin(
      name='go-mod-039.zip',
      sha256='fc6e704f2f6a84ddcdce6de0404e5340fa20c8676181bf5d381b17888107ba84',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.5.zip',
    ),
    origin(
      name='go-mod-040.mod',
      sha256='1350354d52d2287a62336ecc0d56232d4c47699af9bba49c67c2b48254da98f1',
      url='https://proxy.golang.org/github.com/stretchr/objx/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-041.mod',
      sha256='31b2fdcdee870f0f61bffafafb96220967e5bca08a76a920d574216fc1f91355',
      url='https://proxy.golang.org/github.com/stretchr/objx/@v/v0.4.0.mod',
    ),
    origin(
      name='go-mod-042.mod',
      sha256='fff8168d98e6a07156c454a1b6e925509f3177e96c155516d7f96b4079cca3bf',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.7.1.mod',
    ),
    origin(
      name='go-mod-043.mod',
      sha256='e076074c1560ad1dda98b8b00fea6308c4b6ccd06ddd088d22db4626ed68f738',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.8.0.mod',
    ),
    origin(
      name='go-mod-044.zip',
      sha256='d880adf449449120b459a2220f539c69648fd797ded5b745cf3add60ec84081e',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.8.0.zip',
    ),
    origin(
      name='go-mod-045.mod',
      sha256='cf4b63dfc0cfa6a88f2823f2a2957eae11d171565d6ffc52ce9d463919ec873d',
      url='https://proxy.golang.org/github.com/tcnksm/go-latest/@v/v0.0.0-20170313132115-e3007ae9052e.mod',
    ),
    origin(
      name='go-mod-046.zip',
      sha256='68d152482f395d2709dd09e91547d39a75e702e97e58acf2b2813eac8d96a278',
      url='https://proxy.golang.org/github.com/tcnksm/go-latest/@v/v0.0.0-20170313132115-e3007ae9052e.zip',
    ),
    origin(
      name='go-mod-047.mod',
      sha256='b95421189b64764ede9f68472f4dfd21de3c972b28dcb8eb2aa929d106bc690b',
      url='https://proxy.golang.org/golang.org/x/mod/@v/v0.5.1.mod',
    ),
    origin(
      name='go-mod-048.zip',
      sha256='8bed1489120e9428a64aca97c3a0d13065a33d1564593aae45e5c731c488f975',
      url='https://proxy.golang.org/golang.org/x/mod/@v/v0.5.1.zip',
    ),
    origin(
      name='go-mod-049.mod',
      sha256='b315c52647d2da2f76e5cdb9d367e1d6727784236a9bffb612192b19b10a128d',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20220708220712-1185a9018129.mod',
    ),
    origin(
      name='go-mod-050.zip',
      sha256='1c3403330e7c7bc5b1937fa07600b13ac4270e457b76383dd28e08efffe2d738',
      url='https://proxy.golang.org/golang.org/x/net/@v/v0.0.0-20220708220712-1185a9018129.zip',
    ),
    origin(
      name='go-mod-051.mod',
      sha256='f033333096fe198f3151deed93f2deba74e50bbfe7739134045bc3b7ce4a5024',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20220520151302-bc2c85ada10a.mod',
    ),
    origin(
      name='go-mod-052.zip',
      sha256='734caf189549ea9b85dd93f58e87e3f3bceaec72229449f5879c3c067a2ad60e',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.0.0-20220520151302-bc2c85ada10a.zip',
    ),
    origin(
      name='go-mod-053.mod',
      sha256='aa5e3ec9bb7b9f681609efac019d9de1a7ba7719248ff1eaa27e78882db3d7f5',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.mod',
    ),
    origin(
      name='go-mod-054.zip',
      sha256='a93010abd3c4f483710c37fb87511a776942f709b4c1820a28d099d448680390',
      url='https://proxy.golang.org/golang.org/x/xerrors/@v/v0.0.0-20191204190536-9bdfabe68543.zip',
    ),
    origin(
      name='go-mod-055.mod',
      sha256='5c306e0d633cd66a11b40e2e5fbbc6da42110db7d72ea3c1524ceb45ee40c33f',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod',
    ),
    origin(
      name='go-mod-056.zip',
      sha256='4e1817f964ca34e545b81afda0325a5e89cf58de2e413d8207c0afddd0fdc15c',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.zip',
    ),
    origin(
      name='go-mod-057.mod',
      sha256='c3b11ba9a0775ff9bc6f11dbb58a1e48cc1e68bac378a8cdc620becc661d4c33',
      url='https://proxy.golang.org/gopkg.in/yaml.v2/@v/v2.4.0.mod',
    ),
    origin(
      name='go-mod-058.zip',
      sha256='ede49e27c4cca6cdd2ec719aed8ea4d363710cceb3d411e7a786fbdec0d391fd',
      url='https://proxy.golang.org/gopkg.in/yaml.v2/@v/v2.4.0.zip',
    ),
    origin(
      name='go-mod-059.mod',
      sha256='21579860a20306fcf43b1bd234d1fba319499c77611b71c05f9bf3ba90dab939',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.0-20200313102051-9f266ea9e77c.mod',
    ),
    origin(
      name='go-mod-060.mod',
      sha256='21579860a20306fcf43b1bd234d1fba319499c77611b71c05f9bf3ba90dab939',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-061.zip',
      sha256='aab8fbc4e6300ea08e6afe1caea18a21c90c79f489f52c53e2f20431f1a9a015',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy for Hover',
  home_page='https://github.com/go-flutter-desktop/hover',
  license='BSD-3-Clause',
)
