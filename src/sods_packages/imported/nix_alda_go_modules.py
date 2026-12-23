# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$TMPDIR"
cat > "$TMPDIR/go-sources" <<'EOF'
go-mod-00.zip github.com/acarl005/stripansi/@v/v0.0.0-20180116102854-5a71ef0e047d.zip
go-mod-00.mod github.com/acarl005/stripansi/@v/v0.0.0-20180116102854-5a71ef0e047d.mod
go-mod-01.zip github.com/!alec!aivazis/survey/v2/@v/v2.3.7.zip
go-mod-01.mod github.com/!alec!aivazis/survey/v2/@v/v2.3.7.mod
go-mod-02.zip github.com/beevik/etree/@v/v1.1.0.zip
go-mod-02.mod github.com/beevik/etree/@v/v1.1.0.mod
go-mod-03.zip github.com/chzyer/readline/@v/v0.0.0-20180603132655-2972be24d48e.zip
go-mod-03.mod github.com/chzyer/readline/@v/v0.0.0-20180603132655-2972be24d48e.mod
go-mod-04.zip github.com/davecgh/go-spew/@v/v1.1.1.zip
go-mod-04.mod github.com/davecgh/go-spew/@v/v1.1.1.mod
go-mod-05.zip github.com/daveyarwood/go-osc/@v/v0.0.0-20200229013406-0675d0af5e0b.zip
go-mod-05.mod github.com/daveyarwood/go-osc/@v/v0.0.0-20200229013406-0675d0af5e0b.mod
go-mod-06.zip github.com/dustin/go-humanize/@v/v1.0.0.zip
go-mod-06.mod github.com/dustin/go-humanize/@v/v1.0.0.mod
go-mod-07.zip github.com/go-test/deep/@v/v1.0.1.zip
go-mod-07.mod github.com/go-test/deep/@v/v1.0.1.mod
go-mod-08.zip github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.zip
go-mod-08.mod github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.mod
go-mod-09.zip github.com/google/uuid/@v/v1.1.1.zip
go-mod-09.mod github.com/google/uuid/@v/v1.1.1.mod
go-mod-10.zip github.com/jackpal/bencode-go/@v/v1.0.0.zip
go-mod-10.mod github.com/jackpal/bencode-go/@v/v1.0.0.mod
go-mod-11.zip github.com/!jeffail/gabs/v2/@v/v2.6.0.zip
go-mod-11.mod github.com/!jeffail/gabs/v2/@v/v2.6.0.mod
go-mod-12.zip github.com/kballard/go-shellquote/@v/v0.0.0-20180428030007-95032a82bc51.zip
go-mod-12.mod github.com/kballard/go-shellquote/@v/v0.0.0-20180428030007-95032a82bc51.mod
go-mod-13.zip github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip
go-mod-13.mod github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod
go-mod-14.zip github.com/mattn/go-colorable/@v/v0.1.2.zip
go-mod-14.mod github.com/mattn/go-colorable/@v/v0.1.2.mod
go-mod-15.zip github.com/mattn/go-isatty/@v/v0.0.8.zip
go-mod-15.mod github.com/mattn/go-isatty/@v/v0.0.8.mod
go-mod-16.zip github.com/mattn/go-runewidth/@v/v0.0.10.zip
go-mod-16.mod github.com/mattn/go-runewidth/@v/v0.0.10.mod
go-mod-17.zip github.com/mgutz/ansi/@v/v0.0.0-20170206155736-9520e82c474b.zip
go-mod-17.mod github.com/mgutz/ansi/@v/v0.0.0-20170206155736-9520e82c474b.mod
go-mod-18.zip github.com/mohae/deepcopy/@v/v0.0.0-20170929034955-c48cc78d4826.zip
go-mod-18.mod github.com/mohae/deepcopy/@v/v0.0.0-20170929034955-c48cc78d4826.mod
go-mod-19.zip github.com/!open!pee!dee!p/xdg/@v/v0.2.0.zip
go-mod-19.mod github.com/!open!pee!dee!p/xdg/@v/v0.2.0.mod
go-mod-20.zip github.com/rivo/uniseg/@v/v0.2.0.zip
go-mod-20.mod github.com/rivo/uniseg/@v/v0.2.0.mod
go-mod-21.zip github.com/rs/zerolog/@v/v1.21.0.zip
go-mod-21.mod github.com/rs/zerolog/@v/v1.21.0.mod
go-mod-22.zip github.com/spf13/cobra/@v/v1.7.0.zip
go-mod-22.mod github.com/spf13/cobra/@v/v1.7.0.mod
go-mod-23.zip github.com/spf13/pflag/@v/v1.0.5.zip
go-mod-23.mod github.com/spf13/pflag/@v/v1.0.5.mod
go-mod-24.zip github.com/vbauerster/mpb/v6/@v/v6.0.2.zip
go-mod-24.mod github.com/vbauerster/mpb/v6/@v/v6.0.2.mod
go-mod-25.zip github.com/!vivid!cortex/ewma/@v/v1.1.1.zip
go-mod-25.mod github.com/!vivid!cortex/ewma/@v/v1.1.1.mod
go-mod-26.zip gitlab.com/gomidi/midi/@v/v1.14.1.zip
go-mod-26.mod gitlab.com/gomidi/midi/@v/v1.14.1.mod
go-mod-27.zip golang.org/x/sys/@v/v0.22.0.zip
go-mod-27.mod golang.org/x/sys/@v/v0.22.0.mod
go-mod-28.zip golang.org/x/term/@v/v0.0.0-20210927222741-03fcf44c2211.zip
go-mod-28.mod golang.org/x/term/@v/v0.0.0-20210927222741-03fcf44c2211.mod
go-mod-29.zip golang.org/x/text/@v/v0.4.0.zip
go-mod-29.mod golang.org/x/text/@v/v0.4.0.mod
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

nix_alda_go_modules = package(
  name='alda-go-modules',
  version='2.3.2',
  sources=(
    origin(
      name='go-mod-00.zip',
      sha256='5169858a54f6f06f3089c45db233290fbaf1ebc2c9776649705b6cd9dc58a40c',
      url='https://proxy.golang.org/github.com/acarl005/stripansi/@v/v0.0.0-20180116102854-5a71ef0e047d.zip',
    ),
    origin(
      name='go-mod-00.mod',
      sha256='f6b7823a49a8022e209ce6337469f380e0d4548ac9edddc502c93e9d2185539c',
      url='https://proxy.golang.org/github.com/acarl005/stripansi/@v/v0.0.0-20180116102854-5a71ef0e047d.mod',
    ),
    origin(
      name='go-mod-01.zip',
      sha256='613a49c86cab69b67fbc8fb0f0b183c23bfdc2700122330c6b53020e01ebad60',
      url='https://proxy.golang.org/github.com/!alec!aivazis/survey/v2/@v/v2.3.7.zip',
    ),
    origin(
      name='go-mod-01.mod',
      sha256='0aaa95b0de99a52cf5fcbb45900647c3e557c42569042cbed9ab240c1cc1df41',
      url='https://proxy.golang.org/github.com/!alec!aivazis/survey/v2/@v/v2.3.7.mod',
    ),
    origin(
      name='go-mod-02.zip',
      sha256='614a33736f8b9262a809f101df5bf71f47777879b1191165b6247d6b67c7468c',
      url='https://proxy.golang.org/github.com/beevik/etree/@v/v1.1.0.zip',
    ),
    origin(
      name='go-mod-02.mod',
      sha256='48462178f90b932f4fec87ac28b6c851658f54f96b4b4f1458cbeef8091bd55d',
      url='https://proxy.golang.org/github.com/beevik/etree/@v/v1.1.0.mod',
    ),
    origin(
      name='go-mod-03.zip',
      sha256='3dc842677887278fb33d25078d375ae6a7a94bb77a8d205ee2230b581b6947a6',
      url='https://proxy.golang.org/github.com/chzyer/readline/@v/v0.0.0-20180603132655-2972be24d48e.zip',
    ),
    origin(
      name='go-mod-03.mod',
      sha256='900b797c531f2df182e431a895ecd3109aacfedfdddab23a48f7c0a9d5a75659',
      url='https://proxy.golang.org/github.com/chzyer/readline/@v/v0.0.0-20180603132655-2972be24d48e.mod',
    ),
    origin(
      name='go-mod-04.zip',
      sha256='6b44a843951f371b7010c754ecc3cabefe815d5ced1c5b9409fb2d697e8a890d',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.zip',
    ),
    origin(
      name='go-mod-04.mod',
      sha256='bcb29393251237b79a17b6c19bf29134f43e8f438c3198988fcd461a1cdf05cc',
      url='https://proxy.golang.org/github.com/davecgh/go-spew/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-05.zip',
      sha256='75905ad77be0c448ab987e352abdd48a5dfe2163041318f5fb83338bc97b3d22',
      url='https://proxy.golang.org/github.com/daveyarwood/go-osc/@v/v0.0.0-20200229013406-0675d0af5e0b.zip',
    ),
    origin(
      name='go-mod-05.mod',
      sha256='e3a0de76f60c51476e7a951a8a3ca0f8edbd56619c6e1538c4a47bb22e6c0270',
      url='https://proxy.golang.org/github.com/daveyarwood/go-osc/@v/v0.0.0-20200229013406-0675d0af5e0b.mod',
    ),
    origin(
      name='go-mod-06.zip',
      sha256='e01916e082a6646ea12d7800d77af43045c27284ff2a0a77e3484509989cc107',
      url='https://proxy.golang.org/github.com/dustin/go-humanize/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-06.mod',
      sha256='149e3cc4c5086fe06604be0bf16260f3881bd7af82b41e48d9291ebb5a0cd83b',
      url='https://proxy.golang.org/github.com/dustin/go-humanize/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-07.zip',
      sha256='ec03019ff149fd2ca8a733123ede222299302917466303a62f184e53f37f26c7',
      url='https://proxy.golang.org/github.com/go-test/deep/@v/v1.0.1.zip',
    ),
    origin(
      name='go-mod-07.mod',
      sha256='d1879e1f0d4d967bad2f1da3782b6094f3697935615575be97d171695c1d4aae',
      url='https://proxy.golang.org/github.com/go-test/deep/@v/v1.0.1.mod',
    ),
    origin(
      name='go-mod-08.zip',
      sha256='1bf70bdb4c889b47b1976370832da79060c36cad282f278f279603200623775c',
      url='https://proxy.golang.org/github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.zip',
    ),
    origin(
      name='go-mod-08.mod',
      sha256='84c69808d21bc6848e1ad78d6b64965433b5baaba665548338b7daa39faa70be',
      url='https://proxy.golang.org/github.com/google/shlex/@v/v0.0.0-20191202100458-e7afc7fbc510.mod',
    ),
    origin(
      name='go-mod-09.zip',
      sha256='2b0cbc45fb0e21c8bfebbae9b04babc196d9f06d9f3b9dec5e2adc8cfd0c1b81',
      url='https://proxy.golang.org/github.com/google/uuid/@v/v1.1.1.zip',
    ),
    origin(
      name='go-mod-09.mod',
      sha256='73da47b6338b00a082fd451aa35a3273d3adc09b8e9bba98dab01091e402af6e',
      url='https://proxy.golang.org/github.com/google/uuid/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-10.zip',
      sha256='26ff0690f131105487d402a021f85868070db93c3176f3345aedb6350407e827',
      url='https://proxy.golang.org/github.com/jackpal/bencode-go/@v/v1.0.0.zip',
    ),
    origin(
      name='go-mod-10.mod',
      sha256='7f3d72c0a5f139380cbfed897a7851b12c10d5a6e6f1e81313aefcee30931d7f',
      url='https://proxy.golang.org/github.com/jackpal/bencode-go/@v/v1.0.0.mod',
    ),
    origin(
      name='go-mod-11.zip',
      sha256='144f1074a532029b0d3dcfcd55d0bd695a9861ac5aa0b0c0a66148ff6d39b586',
      url='https://proxy.golang.org/github.com/!jeffail/gabs/v2/@v/v2.6.0.zip',
    ),
    origin(
      name='go-mod-11.mod',
      sha256='13b73032f6cdcdbefacb38bc4361432e18c0f5c9ac0af1028ffdf33e2c996acc',
      url='https://proxy.golang.org/github.com/!jeffail/gabs/v2/@v/v2.6.0.mod',
    ),
    origin(
      name='go-mod-12.zip',
      sha256='ae4cb7b097dc4eb0c248dff00ed3bbf0f36984c4162ad1d615266084e58bd6cc',
      url='https://proxy.golang.org/github.com/kballard/go-shellquote/@v/v0.0.0-20180428030007-95032a82bc51.zip',
    ),
    origin(
      name='go-mod-12.mod',
      sha256='49a2d6c73f667dc0f46322a0d6acfcba14209bfb76ef7e622d61e1091962ff34',
      url='https://proxy.golang.org/github.com/kballard/go-shellquote/@v/v0.0.0-20180428030007-95032a82bc51.mod',
    ),
    origin(
      name='go-mod-13.zip',
      sha256='d921c42a82279d0ee2b15068660e600897b4141826a9f9fb06998da3c0c9ab41',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.zip',
    ),
    origin(
      name='go-mod-13.mod',
      sha256='de69a149abcfb6500389425af4a48d80203ceccd1d8c2511e3e4bdcc4837f265',
      url='https://proxy.golang.org/github.com/logrusorgru/aurora/@v/v2.0.3+incompatible.mod',
    ),
    origin(
      name='go-mod-14.zip',
      sha256='6f64967892df6c491738811a76842998dfbdf631199a0236346dd59b36d42322',
      url='https://proxy.golang.org/github.com/mattn/go-colorable/@v/v0.1.2.zip',
    ),
    origin(
      name='go-mod-14.mod',
      sha256='a1161e694ac3bdfebf8550b34d8273fafddbe76fda0c62e85440f71799e56b9d',
      url='https://proxy.golang.org/github.com/mattn/go-colorable/@v/v0.1.2.mod',
    ),
    origin(
      name='go-mod-15.zip',
      sha256='0e55980f57ba3e77c8051f46e607adee55ca85f2179e1b78e30f5683007c93ba',
      url='https://proxy.golang.org/github.com/mattn/go-isatty/@v/v0.0.8.zip',
    ),
    origin(
      name='go-mod-15.mod',
      sha256='4f775a89be9a80189a826ef22dc303e389557c558f14bfd40b75b5ef2845e56f',
      url='https://proxy.golang.org/github.com/mattn/go-isatty/@v/v0.0.8.mod',
    ),
    origin(
      name='go-mod-16.zip',
      sha256='030dcf3ea6cb39b34269f119ee5fe5e9d5834daf409e1f3f48c065a45326f4a6',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.10.zip',
    ),
    origin(
      name='go-mod-16.mod',
      sha256='4136aaa23fcb3176a292822f2a8a98ccc7b2fde38a59922c152b006f59d59695',
      url='https://proxy.golang.org/github.com/mattn/go-runewidth/@v/v0.0.10.mod',
    ),
    origin(
      name='go-mod-17.zip',
      sha256='d7c0ff88c53dfca384bb82108a6e5fdc9e11b358d68b67144ff6a285be20a16a',
      url='https://proxy.golang.org/github.com/mgutz/ansi/@v/v0.0.0-20170206155736-9520e82c474b.zip',
    ),
    origin(
      name='go-mod-17.mod',
      sha256='12e14b97ea604f1fcb9f7fcc85ee93d9ba7f858a03469ee29e929a07d55d0a4d',
      url='https://proxy.golang.org/github.com/mgutz/ansi/@v/v0.0.0-20170206155736-9520e82c474b.mod',
    ),
    origin(
      name='go-mod-18.zip',
      sha256='41ba726508a213f4af89e7d58937263ff778e352d591edd422d3a3dc3272585c',
      url='https://proxy.golang.org/github.com/mohae/deepcopy/@v/v0.0.0-20170929034955-c48cc78d4826.zip',
    ),
    origin(
      name='go-mod-18.mod',
      sha256='b9a7cf89e91f1ebda84318befcdfb7e6e53904f28d6ced256e966280a08224a5',
      url='https://proxy.golang.org/github.com/mohae/deepcopy/@v/v0.0.0-20170929034955-c48cc78d4826.mod',
    ),
    origin(
      name='go-mod-19.zip',
      sha256='37c77a312152ee1658af7a29a34d9fc0cf5d10dc02ce6ab1e9679c26d4f59f51',
      url='https://proxy.golang.org/github.com/!open!pee!dee!p/xdg/@v/v0.2.0.zip',
    ),
    origin(
      name='go-mod-19.mod',
      sha256='6c5a0ad9ecf3283a8217446a3804ccddcf237fc8dbc3be86c9d82e26a4074de9',
      url='https://proxy.golang.org/github.com/!open!pee!dee!p/xdg/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-20.zip',
      sha256='3199d94be50284142220662ca3b00e19ddd1debe4e80ddc745ff4203ecb601c0',
      url='https://proxy.golang.org/github.com/rivo/uniseg/@v/v0.2.0.zip',
    ),
    origin(
      name='go-mod-20.mod',
      sha256='6c7318a27a8d5473a8eb661e75fb00528176e0efc59310ed277ca13bd12a53f1',
      url='https://proxy.golang.org/github.com/rivo/uniseg/@v/v0.2.0.mod',
    ),
    origin(
      name='go-mod-21.zip',
      sha256='bb7aa934fc89548dabf71c27427eab5920c9014af6cd06f53175411df09a4241',
      url='https://proxy.golang.org/github.com/rs/zerolog/@v/v1.21.0.zip',
    ),
    origin(
      name='go-mod-21.mod',
      sha256='73d620ecd53e9aca90bc4185d73807145b832d0c98b45d83fae46359899c21ea',
      url='https://proxy.golang.org/github.com/rs/zerolog/@v/v1.21.0.mod',
    ),
    origin(
      name='go-mod-22.zip',
      sha256='9c16bb89286a9360eee6ba2c2393c38977db76ebd9a7f5d6439f3ff980315052',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.7.0.zip',
    ),
    origin(
      name='go-mod-22.mod',
      sha256='89791ecf37f8e107534b759530be9a252a6a50108bd4569af8b6cf80b9bc19c1',
      url='https://proxy.golang.org/github.com/spf13/cobra/@v/v1.7.0.mod',
    ),
    origin(
      name='go-mod-23.zip',
      sha256='fc6e704f2f6a84ddcdce6de0404e5340fa20c8676181bf5d381b17888107ba84',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.5.zip',
    ),
    origin(
      name='go-mod-23.mod',
      sha256='16c6dfc0eb58eb3c9113ce197d460c6725c647e4688ac26d31c8ed69f1ebbc68',
      url='https://proxy.golang.org/github.com/spf13/pflag/@v/v1.0.5.mod',
    ),
    origin(
      name='go-mod-24.zip',
      sha256='3cc8bc002bba735fbc350fa050751a806a426be0b783dd568690576abf6b7d44',
      url='https://proxy.golang.org/github.com/vbauerster/mpb/v6/@v/v6.0.2.zip',
    ),
    origin(
      name='go-mod-24.mod',
      sha256='6e3d1cd00f3e51fe50d7aed4b53f1787caeb126c6d91324aea1742c1e319a1be',
      url='https://proxy.golang.org/github.com/vbauerster/mpb/v6/@v/v6.0.2.mod',
    ),
    origin(
      name='go-mod-25.zip',
      sha256='eebee7c0f20e96abbda1611ed2a3d26b4c2c10393caa6a2dfd1605763a5c1a12',
      url='https://proxy.golang.org/github.com/!vivid!cortex/ewma/@v/v1.1.1.zip',
    ),
    origin(
      name='go-mod-25.mod',
      sha256='dea72064cf5bd0499f16acecd41788b587a09e62a5d9ad5cd8d378982761613a',
      url='https://proxy.golang.org/github.com/!vivid!cortex/ewma/@v/v1.1.1.mod',
    ),
    origin(
      name='go-mod-26.zip',
      sha256='528238c99f1af95955632dc2b1d3a5ffc905f727621c5ee587ad302f23f157bf',
      url='https://proxy.golang.org/gitlab.com/gomidi/midi/@v/v1.14.1.zip',
    ),
    origin(
      name='go-mod-26.mod',
      sha256='9d1ab5aaa01b3646051397833c8ff9cc82d5d8b46864be508c1d5e1a5155e180',
      url='https://proxy.golang.org/gitlab.com/gomidi/midi/@v/v1.14.1.mod',
    ),
    origin(
      name='go-mod-27.zip',
      sha256='2434299f530b049a5c8121d6465751ce58bd62f939afde34c442f79c88e9033c',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.22.0.zip',
    ),
    origin(
      name='go-mod-27.mod',
      sha256='d227b325f621f4ebe28d39ba773ea99b870f393b7c09c34592c365b16dd560de',
      url='https://proxy.golang.org/golang.org/x/sys/@v/v0.22.0.mod',
    ),
    origin(
      name='go-mod-28.zip',
      sha256='3adf713afa49fe26580ffe4adb1f4fb2f4921c945301aa5a9fb6d34031fa30cd',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.0.0-20210927222741-03fcf44c2211.zip',
    ),
    origin(
      name='go-mod-28.mod',
      sha256='740794e2914f5cc87e25656c5843222b2c65665821205f45632a0477c8d3f79b',
      url='https://proxy.golang.org/golang.org/x/term/@v/v0.0.0-20210927222741-03fcf44c2211.mod',
    ),
    origin(
      name='go-mod-29.zip',
      sha256='16af01ae1aacbb027662d39662bd52e92e288ba4ce104ea0116534a81dfd3c30',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.4.0.zip',
    ),
    origin(
      name='go-mod-29.mod',
      sha256='15929e76fce04aea4c92a354426bb43370684645a4ee03f2e75d0c2eb1466304',
      url='https://proxy.golang.org/golang.org/x/text/@v/v0.4.0.mod',
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Go module proxy sources for Alda',
  home_page='https://alda.io',
  license='EPL-2.0',
)
