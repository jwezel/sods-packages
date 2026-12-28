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
go-mod-000.mod charm.land/lipgloss/v2/@v/v2.0.1.mod
go-mod-001.zip charm.land/lipgloss/v2/@v/v2.0.1.zip
go-mod-002.mod charm.land/log/v2/@v/v2.0.0.mod
go-mod-003.zip charm.land/log/v2/@v/v2.0.0.zip
go-mod-004.mod github.com/!burnt!sushi/toml/@v/v1.6.0.mod
go-mod-005.zip github.com/!burnt!sushi/toml/@v/v1.6.0.zip
go-mod-006.mod github.com/adrg/xdg/@v/v0.5.3.mod
go-mod-007.zip github.com/adrg/xdg/@v/v0.5.3.zip
go-mod-008.mod github.com/charmbracelet/colorprofile/@v/v0.4.2.mod
go-mod-009.zip github.com/charmbracelet/colorprofile/@v/v0.4.2.zip
go-mod-010.mod github.com/charmbracelet/ultraviolet/@v/v0.0.0-20251205161215-1948445e3318.mod
go-mod-011.zip github.com/charmbracelet/ultraviolet/@v/v0.0.0-20251205161215-1948445e3318.zip
go-mod-012.mod github.com/charmbracelet/x/ansi/@v/v0.11.6.mod
go-mod-013.zip github.com/charmbracelet/x/ansi/@v/v0.11.6.zip
go-mod-014.mod github.com/charmbracelet/x/term/@v/v0.2.2.mod
go-mod-015.zip github.com/charmbracelet/x/term/@v/v0.2.2.zip
go-mod-016.mod github.com/charmbracelet/x/termios/@v/v0.1.1.mod
go-mod-017.zip github.com/charmbracelet/x/termios/@v/v0.1.1.zip
go-mod-018.mod github.com/charmbracelet/x/windows/@v/v0.2.2.mod
go-mod-019.zip github.com/charmbracelet/x/windows/@v/v0.2.2.zip
go-mod-020.mod github.com/clipperhouse/displaywidth/@v/v0.11.0.mod
go-mod-021.zip github.com/clipperhouse/displaywidth/@v/v0.11.0.zip
go-mod-022.mod github.com/clipperhouse/uax29/v2/@v/v2.7.0.mod
go-mod-023.zip github.com/clipperhouse/uax29/v2/@v/v2.7.0.zip
go-mod-024.mod github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.mod
go-mod-025.mod github.com/creack/pty/@v/v1.1.24.mod
go-mod-026.zip github.com/creack/pty/@v/v1.1.24.zip
go-mod-027.mod github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.mod
go-mod-028.zip github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.zip
go-mod-029.mod github.com/frankban/quicktest/@v/v1.14.6.mod
go-mod-030.zip github.com/frankban/quicktest/@v/v1.14.6.zip
go-mod-031.mod github.com/fsnotify/fsnotify/@v/v1.9.0.mod
go-mod-032.zip github.com/fsnotify/fsnotify/@v/v1.9.0.zip
go-mod-033.mod github.com/go-logfmt/logfmt/@v/v0.6.0.mod
go-mod-034.zip github.com/go-logfmt/logfmt/@v/v0.6.0.zip
go-mod-035.mod github.com/go-quicktest/qt/@v/v1.101.0.mod
go-mod-036.zip github.com/go-quicktest/qt/@v/v1.101.0.zip
go-mod-037.mod github.com/go-viper/mapstructure/v2/@v/v2.4.0.mod
go-mod-038.zip github.com/go-viper/mapstructure/v2/@v/v2.4.0.zip
go-mod-039.mod github.com/gobwas/glob/@v/v0.2.3.mod
go-mod-040.zip github.com/gobwas/glob/@v/v0.2.3.zip
go-mod-041.mod github.com/google/go-cmp/@v/v0.7.0.mod
go-mod-042.zip github.com/google/go-cmp/@v/v0.7.0.zip
go-mod-043.mod github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.mod
go-mod-044.zip github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.zip
go-mod-045.mod github.com/inconshreveable/mousetrap/@v/v1.1.0.mod
go-mod-046.zip github.com/inconshreveable/mousetrap/@v/v1.1.0.zip
go-mod-047.mod github.com/kr/pretty/@v/v0.2.1.mod
go-mod-048.mod github.com/kr/pretty/@v/v0.3.1.mod
go-mod-049.zip github.com/kr/pretty/@v/v0.3.1.zip
go-mod-050.mod github.com/kr/pty/@v/v1.1.1.mod
go-mod-051.mod github.com/kr/text/@v/v0.1.0.mod
go-mod-052.mod github.com/kr/text/@v/v0.2.0.mod
go-mod-053.zip github.com/kr/text/@v/v0.2.0.zip
go-mod-054.mod github.com/lucasb-eyer/go-colorful/@v/v1.3.0.mod
go-mod-055.zip github.com/lucasb-eyer/go-colorful/@v/v1.3.0.zip
go-mod-056.mod github.com/mattn/go-runewidth/@v/v0.0.19.mod
go-mod-057.zip github.com/mattn/go-runewidth/@v/v0.0.19.zip
go-mod-058.mod github.com/muesli/cancelreader/@v/v0.2.2.mod
go-mod-059.zip github.com/muesli/cancelreader/@v/v0.2.2.zip
go-mod-060.mod github.com/otiai10/copy/@v/v1.14.1.mod
go-mod-061.zip github.com/otiai10/copy/@v/v1.14.1.zip
go-mod-062.mod github.com/otiai10/mint/@v/v1.6.3.mod
go-mod-063.zip github.com/otiai10/mint/@v/v1.6.3.zip
go-mod-064.mod github.com/pelletier/go-toml/v2/@v/v2.2.4.mod
go-mod-065.zip github.com/pelletier/go-toml/v2/@v/v2.2.4.zip
go-mod-066.mod github.com/pmezard/go-difflib/@v/v1.0.1-0.20181226105442-5d4384ee4fb2.mod
go-mod-067.zip github.com/pmezard/go-difflib/@v/v1.0.1-0.20181226105442-5d4384ee4fb2.zip
go-mod-068.mod github.com/rivo/uniseg/@v/v0.4.7.mod
go-mod-069.zip github.com/rivo/uniseg/@v/v0.4.7.zip
go-mod-070.mod github.com/rogpeppe/go-internal/@v/v1.14.1.mod
go-mod-071.zip github.com/rogpeppe/go-internal/@v/v1.14.1.zip
go-mod-072.mod github.com/russross/blackfriday/v2/@v/v2.1.0.mod
go-mod-073.mod github.com/sagikazarmark/locafero/@v/v0.11.0.mod
go-mod-074.zip github.com/sagikazarmark/locafero/@v/v0.11.0.zip
go-mod-075.mod github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.mod
go-mod-076.zip github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.zip
go-mod-077.mod github.com/spf13/afero/@v/v1.15.0.mod
go-mod-078.zip github.com/spf13/afero/@v/v1.15.0.zip
go-mod-079.mod github.com/spf13/cast/@v/v1.10.0.mod
go-mod-080.zip github.com/spf13/cast/@v/v1.10.0.zip
go-mod-081.mod github.com/spf13/cobra/@v/v1.10.2.mod
go-mod-082.zip github.com/spf13/cobra/@v/v1.10.2.zip
go-mod-083.mod github.com/spf13/pflag/@v/v1.0.10.mod
go-mod-084.zip github.com/spf13/pflag/@v/v1.0.10.zip
go-mod-085.mod github.com/spf13/pflag/@v/v1.0.9.mod
go-mod-086.mod github.com/spf13/viper/@v/v1.21.0.mod
go-mod-087.zip github.com/spf13/viper/@v/v1.21.0.zip
go-mod-088.mod github.com/stretchr/testify/@v/v1.11.1.mod
go-mod-089.zip github.com/stretchr/testify/@v/v1.11.1.zip
go-mod-090.mod github.com/stretchr/testify/@v/v1.12.1.mod
go-mod-091.zip github.com/stretchr/testify/@v/v1.12.1.zip
go-mod-092.mod github.com/subosito/gotenv/@v/v1.6.0.mod
go-mod-093.zip github.com/subosito/gotenv/@v/v1.6.0.zip
go-mod-094.mod github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.mod
go-mod-095.zip github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.zip
go-mod-096.mod go.etcd.io/bbolt/@v/v1.4.3.mod
go-mod-097.zip go.etcd.io/bbolt/@v/v1.4.3.zip
go-mod-098.mod go.etcd.io/bbolt/@v/v1.5.0.mod
go-mod-099.zip go.etcd.io/bbolt/@v/v1.5.0.zip
go-mod-100.mod go.yaml.in/yaml/v3/@v/v3.0.4.mod
go-mod-101.zip go.yaml.in/yaml/v3/@v/v3.0.4.zip
go-mod-102.mod go.yaml.in/yaml/v3/@v/v3.0.5.mod
go-mod-103.zip go.yaml.in/yaml/v3/@v/v3.0.5.zip
go-mod-104.mod golang.org/x/exp/@v/v0.0.0-20240719175910-8a7402abbf56.mod
go-mod-105.zip golang.org/x/exp/@v/v0.0.0-20240719175910-8a7402abbf56.zip
go-mod-106.mod golang.org/x/sync/@v/v0.20.0.mod
go-mod-107.zip golang.org/x/sync/@v/v0.20.0.zip
go-mod-108.mod golang.org/x/sync/@v/v0.21.0.mod
go-mod-109.zip golang.org/x/sync/@v/v0.21.0.zip
go-mod-110.mod golang.org/x/sync/@v/v0.22.0.mod
go-mod-111.zip golang.org/x/sync/@v/v0.22.0.zip
go-mod-112.mod golang.org/x/sys/@v/v0.45.0.mod
go-mod-113.zip golang.org/x/sys/@v/v0.45.0.zip
go-mod-114.mod golang.org/x/sys/@v/v0.46.0.mod
go-mod-115.zip golang.org/x/sys/@v/v0.46.0.zip
go-mod-116.mod golang.org/x/sys/@v/v0.47.0.mod
go-mod-117.zip golang.org/x/sys/@v/v0.47.0.zip
go-mod-118.mod golang.org/x/term/@v/v0.41.0.mod
go-mod-119.zip golang.org/x/term/@v/v0.41.0.zip
go-mod-120.mod golang.org/x/text/@v/v0.28.0.mod
go-mod-121.zip golang.org/x/text/@v/v0.28.0.zip
go-mod-122.mod gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod
go-mod-123.mod gopkg.in/check.v1/@v/v1.0.0-20201130134442-10cb98267c6c.mod
go-mod-124.zip gopkg.in/check.v1/@v/v1.0.0-20201130134442-10cb98267c6c.zip
go-mod-125.mod gopkg.in/yaml.v3/@v/v3.0.1.mod
go-mod-126.zip gopkg.in/yaml.v3/@v/v3.0.1.zip
go-mod-127.mod mvdan.cc/sh/v3/@v/v3.13.1.mod
go-mod-128.zip mvdan.cc/sh/v3/@v/v3.13.1.zip
EOF
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  dest=$(sed -n "s|^$name ||p" "$TMPDIR/go-sources")
  [ -n "$dest" ] || continue
  mkdir -p "$out/$(dirname "$dest")"
  cp "$path" "$out/$dest"
done <<SOURCES
$SODS_SOURCES
SOURCES''')
  )

nix_treefmt_go_modules = package(
  name='treefmt-go-modules',
  version='2.6.0',
  sources=(
    origin(
      name='go-mod-000.mod',
      sha256='42c614bc366fd20ed3452355fbcc9d10153fb41a7135292bb0ed17f431b8ffff',
      url='https://proxy.golang.org/charm.land/lipgloss/v2/@v/v2.0.1.mod',
    ),
    origin(
      name='go-mod-001.zip',
      sha256='c526d8ecd084d984f6ec4b05e8925de46fec0bc7271b584bf241cd4303dc3135',
      url='https://proxy.golang.org/charm.land/lipgloss/v2/@v/v2.0.1.zip',
    ),
    origin(
      name='go-mod-002.mod',
      sha256='dc7be2ea3973433d3fa8ba3d2c3ae781126fd8e3c7f45df071a7b0d31de46575',
      url='https://proxy.golang.org/charm.land/log/v2/@v/v2.0.0.mod',
    ),
    origin(
      name='go-mod-003.zip',
      sha256='adebd1b7aa60b29c042742b0f81c840e6c2028dd077a313eaa97cdb39e0aa323',
      url='https://proxy.golang.org/charm.land/log/v2/@v/v2.0.0.zip',
    ),
    origin(
      name='go-mod-004.mod',
      sha256='45d78b80571999b6a258da0f21673da39e6b501349c033a4acd169437411d733',
      url='https://proxy.golang.org/github.com/!burnt!sushi/toml/@v/v1.6.0.mod',
    ),
    origin(
      name='go-mod-005.zip',
      sha256='01f03d6c3f4bfee108bda3202407b54ac0c295b8302a1315512f12ac05011fd8',
      url='https://proxy.golang.org/github.com/!burnt!sushi/toml/@v/v1.6.0.zip',
    ),
    origin(
      name='go-mod-006.mod',
      sha256='a90821b125d2e3cb77c833f7b7e34e7e8ce7502f07fcb101b5cfea7f14dfeea1',
      url='https://proxy.golang.org/github.com/adrg/xdg/@v/v0.5.3.mod',
    ),
    origin(
      name='go-mod-007.zip',
      sha256='52847b48afcd46cfd312bc857a8df08643cfffc4103d59a40c3ce648e0196c13',
      url='https://proxy.golang.org/github.com/adrg/xdg/@v/v0.5.3.zip',
    ),
    origin(
      name='go-mod-008.mod',
      sha256='4c7acbe70a4f634f1e16ad7954df7ba63d02db2fc9bdfdea97b083ad61d82ce1',
      url='https://proxy.golang.org/github.com/charmbracelet/colorprofile/@v/v0.4.2.mod',
    ),
    origin(
      name='go-mod-009.zip',
      sha256='023406b220801b70506075b274290a5acd87c82d54d6b57d63b2f0a97e685d2c',
      url='https://proxy.golang.org/github.com/charmbracelet/colorprofile/@v/v0.4.2.zip',
    ),
    origin(
      name='go-mod-010.mod',
      sha256='6f453ff674c001d13fcd72f55639ac4af8410d19fe1118254677f87f7f681924',
      url='https://proxy.golang.org/github.com/charmbracelet/ultraviolet/@v/v0.0.0-20251205161215-1948445e3318.mod',
    ),
    origin(
      name='go-mod-011.zip',
      sha256='89fda19dc93713dae50d21712027e74cbc4c150869d7e009da28cded815c1260',
      url='https://proxy.golang.org/github.com/charmbracelet/ultraviolet/@v/v0.0.0-20251205161215-1948445e3318.zip',
    ),
    origin(
      name='go-mod-012.mod',
      sha256='e442ad308abf0c5082e71ae07c72d8ac18255c5002522c433aa46bf8c8ab209a',
      url='https://proxy.golang.org/github.com/charmbracelet/x/ansi/@v/v0.11.6.mod',
    ),
    origin(
      name='go-mod-013.zip',
      sha256='e230469009979cb557984f7a8e67715234a5442ca870cbcc85e9345a865b8012',
      url='https://proxy.golang.org/github.com/charmbracelet/x/ansi/@v/v0.11.6.zip',
    ),
    origin(
      name='go-mod-014.mod',
      sha256='6df18166815b45f523a79580acfa95f12990a1568e6325f9d60b5825df952962',
      url='https://proxy.golang.org/github.com/charmbracelet/x/term/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-015.zip',
      sha256='0452a430f7e6882393f81ba19a70a63709960acb9743e1199a7b04d908e6b506',
      url='https://proxy.golang.org/github.com/charmbracelet/x/term/@v/v0.2.2.zip',
    ),
    origin(
      name='go-mod-016.mod',
      sha256='4094a8d0a57055f0bfb8a1191e69ee282e2de40d3ab7724cc134ca26fc02b9d1',
      url='https://proxy.golang.org/github.com/charmbracelet/x/termios/@v/v0.1.1.mod',
    ),
    origin(
      name='go-mod-017.zip',
      sha256='3dd9823ed5db08d398c276e216e4150560d3a6894814c4404251b4210b22abed',
      url='https://proxy.golang.org/github.com/charmbracelet/x/termios/@v/v0.1.1.zip',
    ),
    origin(
      name='go-mod-018.mod',
      sha256='2256def13bee56024d8300ad8474563bb2b0d5f769ac9ca9f89868cab014b6e3',
      url='https://proxy.golang.org/github.com/charmbracelet/x/windows/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-019.zip',
      sha256='fb3f82357ad9a8a25a42dfa1880434149dd6fcc43e0b32a03664f72082ce5c2f',
      url='https://proxy.golang.org/github.com/charmbracelet/x/windows/@v/v0.2.2.zip',
    ),
    origin(
      name='go-mod-020.mod',
      sha256='643bf909351d7bc8ff29a8a7bb44cca11efe181ed66e5efe57d695bb023effb3',
      url='https://proxy.golang.org/github.com/clipperhouse/displaywidth/@v/v0.11.0.mod',
    ),
    origin(
      name='go-mod-021.zip',
      sha256='27830c91cdfb2a648748db21f7a2734dcb50d21c620edde51d488ba4e7967e3d',
      url='https://proxy.golang.org/github.com/clipperhouse/displaywidth/@v/v0.11.0.zip',
    ),
    origin(
      name='go-mod-022.mod',
      sha256='f3c5f4e4f9e7fb16aea5fd9dc5f24c3ff9c157b1a67576c0f2140117589507a0',
      url='https://proxy.golang.org/github.com/clipperhouse/uax29/v2/@v/v2.7.0.mod',
    ),
    origin(
      name='go-mod-023.zip',
      sha256='67b1278f1ffb4e4d783a390e48fe7396864650138e785d4b4bfca5914333f761',
      url='https://proxy.golang.org/github.com/clipperhouse/uax29/v2/@v/v2.7.0.zip',
    ),
    origin(
      name='go-mod-024.mod',
      sha256='bb81a9e2d14d9a586f0591853bdaad230d8cdf0d8d6ffa71dddae249ad573cc9',
      url='https://proxy.golang.org/github.com/cpuguy83/go-md2man/v2/@v/v2.0.6.mod',
    ),
    origin(
      name='go-mod-025.mod',
      sha256='a3979fd32c00f35d17eb3b97d0b3cc6f4efb057bf78271361fa773531e601531',
      url='https://proxy.golang.org/github.com/creack/pty/@v/v1.1.24.mod',
    ),
    origin(
      name='go-mod-026.zip',
      sha256='754e25253e76a5583b80d57d3add3afe68fc4d9f2a490968a9d1eda8c8fd8815',
      url='https://proxy.golang.org/github.com/creack/pty/@v/v1.1.24.zip',
    ),
    origin(
      name='go-mod-027.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.mod',
    ),
    origin(
      name='go-mod-028.zip',
      sha256='b4d0923b169b194f0016ec46f3df1ab0c68e27999743e43fe2de59ecb2484128',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.2-0.20180830191138-d8f796af33cc.zip',
    ),
    origin(
      name='go-mod-029.mod',
      sha256='68b2ad84a2273d23bac4a5741775a3fa594a07d2a71f80e847a7d63c53a5bd9f',
      url='https://proxy.golang.org/github.com/frankban/quicktest/@v/v1.14.6.mod',
    ),
    origin(
      name='go-mod-030.zip',
      sha256='8c7377023523780b2a6508f3c06bd3bbefd3dda064533ad6ff6724986234988d',
      url='https://proxy.golang.org/github.com/frankban/quicktest/@v/v1.14.6.zip',
    ),
    origin(
      name='go-mod-031.mod',
      sha256='da3713c5c57d252d25520de0e6b397b033858b3aff5dddf21164abe3297c9ff9',
      url='https://proxy.golang.org/github.com/fsnotify/fsnotify/@v/v1.9.0.mod',
    ),
    origin(
      name='go-mod-032.zip',
      sha256='94e64824b23591b7aa504e3321d5ec3f57de88f4d49882eaefbbf6820dab746e',
      url='https://proxy.golang.org/github.com/fsnotify/fsnotify/@v/v1.9.0.zip',
    ),
    origin(
      name='go-mod-033.mod',
      sha256='a63b6dae8cbfb2b603e7ac0233820cb9839b865555dcd8fba2277b8fd72869a0',
      url='https://proxy.golang.org/github.com/go-logfmt/logfmt/@v/v0.6.0.mod',
    ),
    origin(
      name='go-mod-034.zip',
      sha256='a49c00cff30c02d9c09a4974ce91215bfe37f528a74f129576697869a1b8c630',
      url='https://proxy.golang.org/github.com/go-logfmt/logfmt/@v/v0.6.0.zip',
    ),
    origin(
      name='go-mod-035.mod',
      sha256='426979baa4c0dfd12362f1e0b977a271e8f9bf1405ae65ba9cee91fcd52cfc2f',
      url='https://proxy.golang.org/github.com/go-quicktest/qt/@v/v1.101.0.mod',
    ),
    origin(
      name='go-mod-036.zip',
      sha256='9d2e17cfeef165f9d859926dcd4b0586bc78785cb575a31a76effd195d0e5580',
      url='https://proxy.golang.org/github.com/go-quicktest/qt/@v/v1.101.0.zip',
    ),
    origin(
      name='go-mod-037.mod',
      sha256='5393fe364f1a200c6a84ee2c7bf727f02c9e0b1f844ca13b188ca925f4718b08',
      url='https://proxy.golang.org/github.com/go-viper/mapstructure/v2/@v/v2.4.0.mod',
    ),
    origin(
      name='go-mod-038.zip',
      sha256='33e0398e34eca4b1b8c9d91318dd3be871811aee6e2ababc82c02280dcca296a',
      url='https://proxy.golang.org/github.com/go-viper/mapstructure/v2/@v/v2.4.0.zip',
    ),
    origin(
      name='go-mod-039.mod',
      sha256='b5c6b172adc1878cd8e690ba9123b0a65753bacb38d87e6d683aca136d435578',
      url='https://proxy.golang.org/github.com/gobwas/glob/@v/v0.2.3.mod',
    ),
    origin(
      name='go-mod-040.zip',
      sha256='0cfe486cd63d45ed4cb5863ff1cbd14b15e4b9380dcbf80ff26991b4049f4fdf',
      url='https://proxy.golang.org/github.com/gobwas/glob/@v/v0.2.3.zip',
    ),
    origin(
      name='go-mod-041.mod',
      sha256='31c874a1d2a18e62b0550f823ce7a575c8dec7f8fd9d4fa1959bb12d7f7c0f14',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.7.0.mod',
    ),
    origin(
      name='go-mod-042.zip',
      sha256='64a9ce046f2c320e3783fba0d1f4a15f8a18f0b009b67bf27f7630919db3f539',
      url='https://proxy.golang.org/github.com/google/go-cmp/@v/v0.7.0.zip',
    ),
    origin(
      name='go-mod-043.mod',
      sha256='84c69808d21bc6848e1ad78d6b64965433b5baaba665548338b7daa39faa70be',
      url='https://proxy.golang.org/github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.mod',
    ),
    origin(
      name='go-mod-044.zip',
      sha256='1bf70bdb4c889b47b1976370832da79060c36cad282f278f279603200623775c',
      url='https://proxy.golang.org/github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.zip',
    ),
    origin(
      name='go-mod-045.mod',
      sha256='1c1b15911aa8a0bd5cd0f6670ec23d1086496f3615fdf53306aff2b476ce9be1',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-046.zip',
      sha256='526674de624d7db108cfe7653ef110ccdfd97bc85026254224815567928ed243',
      url='https://proxy.golang.org/github.com/inconshreveable/mousetrap/@v/v1.1.0.zip',
    ),
    origin(
      name='go-mod-047.mod',
      sha256='c2ae28bd5bb8e8f9076955126768ab7a147952deea9fdbcb373c53cc18870f82',
      url='https://proxy.golang.org/github.com/kr/pretty/@v/v0.2.1.mod',
    ),
    origin(
      name='go-mod-048.mod',
      sha256='84f3e40803b1ebd4a802e55794b9997df0b173c4809e8572ff9042ec558ca1bc',
      url='https://proxy.golang.org/github.com/kr/pretty/@v/v0.3.1.mod',
    ),
    origin(
      name='go-mod-049.zip',
      sha256='ecf5a4af24826c3ad758ce06410ca08e2d58e4d95053be3b9dde2e14852c0cdc',
      url='https://proxy.golang.org/github.com/kr/pretty/@v/v0.3.1.zip',
    ),
    origin(
      name='go-mod-050.mod',
      sha256='6da4c9c7364446894e5ef877e19f985cd51d671ce6e8f4ca87862b449f6dd7f6',
      url='https://proxy.golang.org/github.com/kr/pty/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-051.mod',
      sha256='2fba9529e5c13dde62f371ef7383baf04d7132501dac6aa08e910f9ec0bf85c5',
      url='https://proxy.golang.org/github.com/kr/text/@v/v0.1.0.mod',
    ),
    origin(
      name='go-mod-052.mod',
      sha256='f63879b204f6ce895cea53594b814f5ac0af08486b33b1ca79c657384efbc726',
      url='https://proxy.golang.org/github.com/kr/text/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-053.zip',
      sha256='368eb318f91a5b67be905c47032ab5c31a1d49a97848b1011a0d0a2122b30ba4',
      url='https://proxy.golang.org/github.com/kr/text/@v/v0.2.0.zip',
    ),
    origin(
      name='go-mod-054.mod',
      sha256='84f9c38e9884ab013c837cb16aee139500d3d5c6ccab02439881db2ecf28f660',
      url='https://proxy.golang.org/github.com/lucasb-eyer/go-colorful/@v/v1.3.0.mod',
    ),
    origin(
      name='go-mod-055.zip',
      sha256='9c7c8ac20d1b2ffe1b43956e6be94c979d9d42f2ecc182d1bbb2c91f11647c15',
      url='https://proxy.golang.org/github.com/lucasb-eyer/go-colorful/@v/v1.3.0.zip',
    ),
    origin(
      name='go-mod-056.mod',
      sha256='f18f3c73f59d138fd565f9e019b4187136381589e88507704f4618e42d5af58e',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.19.mod',
    ),
    origin(
      name='go-mod-057.zip',
      sha256='4a99857860b6c26557e6d275d737df8bc29a542cc28fb041d47a417515906876',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.19.zip',
    ),
    origin(
      name='go-mod-058.mod',
      sha256='4343f36dcc06d4ce4e170190062b5d224ff5be831f742531ec27a3d709378fe1',
      url='https://proxy.golang.org/github.com/muesli/cancelreader/@v/v0.2.2.mod',
    ),
    origin(
      name='go-mod-059.zip',
      sha256='f0654e7f8f8a49b02ff10a75ccaa0eb08a65aaacbc45f5ba93305276e2ac7f61',
      url='https://proxy.golang.org/github.com/muesli/cancelreader/@v/v0.2.2.zip',
    ),
    origin(
      name='go-mod-060.mod',
      sha256='1eb87103d8f2cdd1c4958b7bcb89bbb1cf33ec01705275b1566af0fbcdf285e5',
      url='https://proxy.golang.org/github.com/otiai10/copy/@v/v1.14.1.mod',
    ),
    origin(
      name='go-mod-061.zip',
      sha256='49097038e9011a539645a60a6da9c49ad3d53ec7ffb1a254b1bdc77f8a9bf5d4',
      url='https://proxy.golang.org/github.com/otiai10/copy/@v/v1.14.1.zip',
    ),
    origin(
      name='go-mod-062.mod',
      sha256='be22d8c0ba6d5494091812dfafd41e7de7ee56f7b8edb6816a07e4bf430a3f32',
      url='https://proxy.golang.org/github.com/otiai10/mint/@v/v1.6.3.mod',
    ),
    origin(
      name='go-mod-063.zip',
      sha256='a6bc9eebf7f25b75c480eac49ffa90bbda43559e31def54576a679fffc8a1a33',
      url='https://proxy.golang.org/github.com/otiai10/mint/@v/v1.6.3.zip',
    ),
    origin(
      name='go-mod-064.mod',
      sha256='72b2ddd20583039d110a50147c63fd1e419a5c4acc1ba8f28881f1df4486abae',
      url='https://proxy.golang.org/github.com/pelletier/go-toml/v2/@v/v2.2.4.mod',
    ),
    origin(
      name='go-mod-065.zip',
      sha256='82162be7b85077f3be49bfe0f1e01f308b9c9554c72a980a22a34432f94885f0',
      url='https://proxy.golang.org/github.com/pelletier/go-toml/v2/@v/v2.2.4.zip',
    ),
    origin(
      name='go-mod-066.mod',
      sha256='74b2e766eb215377864d587badf57e95521f692d2a7860b3c7759093f9c9bec2',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.1-0.20181226105442-5d4384ee4fb2.mod',
    ),
    origin(
      name='go-mod-067.zip',
      sha256='24ff45e356f638a53bd0c89fff961fbeaecfdb0dc5e482ceed0a2230e0e5f3b7',
      url='https://proxy.golang.org/github.com/pmezard/go-difflib/@v/v1.0.1-0.20181226105442-5d4384ee4fb2.zip',
    ),
    origin(
      name='go-mod-068.mod',
      sha256='a1e174890fc9f252450211fadeb53756f9cf5ab7b19697765f9fb255f81ea898',
      url='https://proxy.golang.org/github.com/rivo/uniseg/@v/v0.4.7.mod',
    ),
    origin(
      name='go-mod-069.zip',
      sha256='b995e4aa0cc1e5779cc61138ac925cb8c1e963e40c80e4b93ee8553812ebb792',
      url='https://proxy.golang.org/github.com/rivo/uniseg/@v/v0.4.7.zip',
    ),
    origin(
      name='go-mod-070.mod',
      sha256='5146850223a460d7bfb5e3e4caf323337f745903e829c96083bd2c9a722caf8d',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.14.1.mod',
    ),
    origin(
      name='go-mod-071.zip',
      sha256='ab3d18283cef2f46ddfd489b6b14b970eb7dbbb642786f025ee1ac5291dc4e70',
      url='https://proxy.golang.org/github.com/rogpeppe/go-internal/@v/v1.14.1.zip',
    ),
    origin(
      name='go-mod-072.mod',
      sha256='c39547cce6e866e8cfa395d2937bce30801cd07f0b901c2133248f1fba12f58d',
      url='https://proxy.golang.org/github.com/russross/blackfriday/v2/@v/v2.1.0.mod',
    ),
    origin(
      name='go-mod-073.mod',
      sha256='61f9956a081c0abc80468039819c9bc5c1d51236b48f864bce6540cf0e5cbfa4',
      url='https://proxy.golang.org/github.com/sagikazarmark/locafero/@v/v0.11.0.mod',
    ),
    origin(
      name='go-mod-074.zip',
      sha256='6c2a9bdf9567f63caebf47694d94acd4350b1d4d69f13c3188f4e7e82939f6a5',
      url='https://proxy.golang.org/github.com/sagikazarmark/locafero/@v/v0.11.0.zip',
    ),
    origin(
      name='go-mod-075.mod',
      sha256='1a03e9553a071b4371a6e72483b440fda7b591693403531d090286da73c7d1fc',
      url='https://proxy.golang.org/github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.mod',
    ),
    origin(
      name='go-mod-076.zip',
      sha256='6db56fe285f78ba994a77d676d790b1db85a47cc8948a42d4c2f6ca6200b9413',
      url='https://proxy.golang.org/github.com/sourcegraph/conc/@v/v0.3.1-0.20240121214520-5f936abd7ae8.zip',
    ),
    origin(
      name='go-mod-077.mod',
      sha256='b9ecbcbeeccb9da252f2b75a7f05a10c21f874a448a5e1294f115e47ba893e22',
      url='https://proxy.golang.org/github.com/spf13/afero/@v/v1.15.0.mod',
    ),
    origin(
      name='go-mod-078.zip',
      sha256='d03a0bbce87eeaa1c23f0c0276707bb2d59f46efee875d7d7f1d570201be6e1f',
      url='https://proxy.golang.org/github.com/spf13/afero/@v/v1.15.0.zip',
    ),
    origin(
      name='go-mod-079.mod',
      sha256='fef5e4baa2ea6235860469e13b663f5fb26a7047983e05fdb3bf60ea843530f1',
      url='https://proxy.golang.org/github.com/spf13/cast/@v/v1.10.0.mod',
    ),
    origin(
      name='go-mod-080.zip',
      sha256='7c7ba27f9979ada980c2a69f6b2fdf7b4ce1f2b766e245c0a4716f546ad7ddce',
      url='https://proxy.golang.org/github.com/spf13/cast/@v/v1.10.0.zip',
    ),
    origin(
      name='go-mod-081.mod',
      sha256='cc6098fd1118fb3bb349c72bcd6e9c665d3a1b2a516ea9807ee24521ad2ddf8c',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.10.2.mod',
    ),
    origin(
      name='go-mod-082.zip',
      sha256='a00aae6fcd631e0fde52c98604452ff70e1b73c3b8a560d68db15aff5e26872d',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.10.2.zip',
    ),
    origin(
      name='go-mod-083.mod',
      sha256='16c6dfc0eb58eb3c9113ce197d460c6725c647e4688ac26d31c8ed69f1ebbc68',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.10.mod',
    ),
    origin(
      name='go-mod-084.zip',
      sha256='a246b8c9d3daa87d6c634cdfee1bdf7fa53d5817eeef4fa0c6da43edd12de4ca',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.10.zip',
    ),
    origin(
      name='go-mod-085.mod',
      sha256='16c6dfc0eb58eb3c9113ce197d460c6725c647e4688ac26d31c8ed69f1ebbc68',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.9.mod',
    ),
    origin(
      name='go-mod-086.mod',
      sha256='671ff6030ff3b0300240c833789512a5b8819cee89a819db7bb20a6a44906b29',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.21.0.mod',
    ),
    origin(
      name='go-mod-087.zip',
      sha256='4096e4ccdbb74027c49f0dfede6d67193053b0d1c1ecce57543cf3dacc7b249e',
      url='https://proxy.golang.org/github.com/spf13/viper/@v/v1.21.0.zip',
    ),
    origin(
      name='go-mod-088.mod',
      sha256='5846af204043f29df285026109bf32db6519c3d7e1d5c3a65fefb174f9d81d33',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.11.1.mod',
    ),
    origin(
      name='go-mod-089.zip',
      sha256='b7325b561ead5304b72b9f32aebc871ff49b3823667d530a49fd6c8f3adfc96e',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.11.1.zip',
    ),
    origin(
      name='go-mod-090.mod',
      sha256='a6aa921ea6dedc1cbb384d3c1b79c58b6e5d6ce26d13b786ec60a99809ae1daa',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.12.1.mod',
    ),
    origin(
      name='go-mod-091.zip',
      sha256='6874ed1c4b0b7e9feb27989b16c179b36590020633436ae260cefc5f5565589f',
      url='https://proxy.golang.org/github.com/stretchr/testify/@v/v1.12.1.zip',
    ),
    origin(
      name='go-mod-092.mod',
      sha256='8b2d8bc78b5def106360867a82ad82c5a4e9de93542f0a207087bb38384f55bf',
      url='https://proxy.golang.org/github.com/subosito/gotenv/@v/v1.6.0.mod',
    ),
    origin(
      name='go-mod-093.zip',
      sha256='142db3dd2328e744c157e85cf3291d027013b79f92a45984f860fe38bc0f1f8d',
      url='https://proxy.golang.org/github.com/subosito/gotenv/@v/v1.6.0.zip',
    ),
    origin(
      name='go-mod-094.mod',
      sha256='719d53397f5ee7a2a8a47b06acd9ddae063cbe3d6caf38edeca477c2d1fe2cce',
      url='https://proxy.golang.org/github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.mod',
    ),
    origin(
      name='go-mod-095.zip',
      sha256='b8f4270191e08e135e932dfe168769046a4268ec7f3892593b1d773b2c5fa4cf',
      url='https://proxy.golang.org/github.com/xo/terminfo/@v/v0.0.0-20220910002029-abceb7e1c41e.zip',
    ),
    origin(
      name='go-mod-096.mod',
      sha256='b577328e3c40ce8dc76ae277f7bdce40d8917da258e71317fc584381ffc37a11',
      url='https://proxy.golang.org/go.etcd.io/bbolt/@v/v1.4.3.mod',
    ),
    origin(
      name='go-mod-097.zip',
      sha256='3110374ed5e6984200e6360b6488312803fb41516fff556b350d2a1abaa5ecb5',
      url='https://proxy.golang.org/go.etcd.io/bbolt/@v/v1.4.3.zip',
    ),
    origin(
      name='go-mod-098.mod',
      sha256='3acf3f97a95e4028c1bbe27e58a1a6ba4ec8fc510e17d3166c47c50f601b4a2e',
      url='https://proxy.golang.org/go.etcd.io/bbolt/@v/v1.5.0.mod',
    ),
    origin(
      name='go-mod-099.zip',
      sha256='2c350ca36afba707b917529a8049b001c71915c99c152d5e2600ed4bac6fbc37',
      url='https://proxy.golang.org/go.etcd.io/bbolt/@v/v1.5.0.zip',
    ),
    origin(
      name='go-mod-100.mod',
      sha256='2989f8b800605890ad40cf49109b0b6a972bda79d92df236d40ddb798093127e',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.4.mod',
    ),
    origin(
      name='go-mod-101.zip',
      sha256='0317dae56eaa9e9954467c8768fd6a89ba2005f1534e2c26fce5163ad8d2ef31',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.4.zip',
    ),
    origin(
      name='go-mod-102.mod',
      sha256='4bf9de8891d4d71507d92568022f8241fb828d8d0a6c9204c130bf030f3e3b2f',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.5.mod',
    ),
    origin(
      name='go-mod-103.zip',
      sha256='f2d70caa35f66283aec58b889af8c5f07c374c5934be27a738c1215263e19205',
      url='https://proxy.golang.org/go.yaml.in/yaml/v3/@v/v3.0.5.zip',
    ),
    origin(
      name='go-mod-104.mod',
      sha256='ec2cf13c01fcd5b259acf53de81a521bb6ad32b850fd838bf9383e9791039e3d',
      url='https://proxy.golang.org/golang.org/x/exp/@v/v0.0.0-20240719175910-8a7402abbf56.mod',
    ),
    origin(
      name='go-mod-105.zip',
      sha256='8232d7fe1ac8f2d9f05cdce15c7fa64f0c54c6dd35256c5312c1381d1d1eca79',
      url='https://proxy.golang.org/golang.org/x/exp/@v/v0.0.0-20240719175910-8a7402abbf56.zip',
    ),
    origin(
      name='go-mod-106.mod',
      sha256='a3e29e76060bd561060454b1fa2bdcd66674f60c9ca93833b8106355e34c603c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.20.0.mod',
    ),
    origin(
      name='go-mod-107.zip',
      sha256='7179d4d68800f6fdcadb9d4bbf11cbb5df9b40360c89305c203fe20723cbd375',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.20.0.zip',
    ),
    origin(
      name='go-mod-108.mod',
      sha256='a3e29e76060bd561060454b1fa2bdcd66674f60c9ca93833b8106355e34c603c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.21.0.mod',
    ),
    origin(
      name='go-mod-109.zip',
      sha256='ee65459023de7f24836f6e2123144b5329bd0a4d05a87c3c448509378e2e6be7',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.21.0.zip',
    ),
    origin(
      name='go-mod-110.mod',
      sha256='a3e29e76060bd561060454b1fa2bdcd66674f60c9ca93833b8106355e34c603c',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.22.0.mod',
    ),
    origin(
      name='go-mod-111.zip',
      sha256='4bc67d258ce7867cfc1a43765c43d98b4c49b90c46dd0b86f896a5a4909fade0',
      url='https://proxy.golang.org/golang.org/x/sync/@v/v0.22.0.zip',
    ),
    origin(
      name='go-mod-112.mod',
      sha256='57f4393ea18d5446a12363b35c23a616d843fa1669c7121a70a2bc3a9677d665',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.45.0.mod',
    ),
    origin(
      name='go-mod-113.zip',
      sha256='e51c1c88045b4edbe48ad810122131381ff541c89edbd97ef833ed6653b59e6a',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.45.0.zip',
    ),
    origin(
      name='go-mod-114.mod',
      sha256='57f4393ea18d5446a12363b35c23a616d843fa1669c7121a70a2bc3a9677d665',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.46.0.mod',
    ),
    origin(
      name='go-mod-115.zip',
      sha256='36dc83b6bc5884d260cdbd9d09e597b1eed64d15dfdc374ca6e31aef99d533d7',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.46.0.zip',
    ),
    origin(
      name='go-mod-116.mod',
      sha256='57f4393ea18d5446a12363b35c23a616d843fa1669c7121a70a2bc3a9677d665',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.47.0.mod',
    ),
    origin(
      name='go-mod-117.zip',
      sha256='cdac013ddced0262926ec29ffcda645da39670e61c7e5b761e572b6b1809bb1b',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.47.0.zip',
    ),
    origin(
      name='go-mod-118.mod',
      sha256='8968a07ab4c1df34f4b7e9b76fe819957f295e8f796096828bdb085233478bb3',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.41.0.mod',
    ),
    origin(
      name='go-mod-119.zip',
      sha256='91ca75a3f454d5ddede1f58c3e4fc8e169c6f3c037223ac0ac76e78234d22828',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.41.0.zip',
    ),
    origin(
      name='go-mod-120.mod',
      sha256='5114acdbfab7e7a097808d0bd4cdf06e3a3043e4bc5e4e4974715d664502698a',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.28.0.mod',
    ),
    origin(
      name='go-mod-121.zip',
      sha256='46259e1416ae7ec6adf1867c5f9fab32af0476a148e3c95f1dfbb134f4acf48d',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.28.0.zip',
    ),
    origin(
      name='go-mod-122.mod',
      sha256='5c306e0d633cd66a11b40e2e5fbbc6da42110db7d72ea3c1524ceb45ee40c33f',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v0.0.0-20161208181325-20d25e280405.mod',
    ),
    origin(
      name='go-mod-123.mod',
      sha256='6e6e2fca40eb8fe1455e6a08cd39833c7c2e9a2341a81fb181b89d0b1c725f48',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v1.0.0-20201130134442-10cb98267c6c.mod',
    ),
    origin(
      name='go-mod-124.zip',
      sha256='f555684e5c5dacc2850dddb345fef1b8f93f546b72685589789da6d2b062710e',
      url='https://proxy.golang.org/gopkg.in/check.v1/@v/v1.0.0-20201130134442-10cb98267c6c.zip',
    ),
    origin(
      name='go-mod-125.mod',
      sha256='21579860a20306fcf43b1bd234d1fba319499c77611b71c05f9bf3ba90dab939',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.mod',
    ),
    origin(
      name='go-mod-126.zip',
      sha256='aab8fbc4e6300ea08e6afe1caea18a21c90c79f489f52c53e2f20431f1a9a015',
      url='https://proxy.golang.org/gopkg.in/yaml.v3/@v/v3.0.1.zip',
    ),
    origin(
      name='go-mod-127.mod',
      sha256='145d7dae7023c2eaf10b273fcf34143ef95f82cf351f47cc0eedf1a79c266c91',
      url='https://proxy.golang.org/mvdan.cc/sh/v3/@v/v3.13.1.mod',
    ),
    origin(
      name='go-mod-128.zip',
      sha256='f7fdbe40f3d485df9d3ccbebae6754936dfbd59642e04c93926f1313f4e4c046',
      url='https://proxy.golang.org/mvdan.cc/sh/v3/@v/v3.13.1.zip',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy for treefmt',
  home_page='https://github.com/numtide/treefmt',
  license='MIT',
)
