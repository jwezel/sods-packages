# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cargo_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# The GitHub source archive carries no vendored dependencies and the build
# sandbox has no network access.  Fetch every locked crate as an extra source
# and assemble Cargo's vendor directory before building offline.
_BUILD = Shell(
  Text(
    r'''set -eu
mkdir -p vendor .cargo
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  case "$name" in
    'aho-corasick-0.7.20.crate') dir='aho-corasick-0.7.20'; checksum='cc936419f96fa211c1b9166887b38e5e40b19958e5b895be7c1f93adec7071ac' ;;
    'anstream-0.3.0.crate') dir='anstream-0.3.0'; checksum='9e579a7752471abc2a8268df8b20005e3eadd975f585398f17efcfd8d4927371' ;;
    'anstyle-1.0.0.crate') dir='anstyle-1.0.0'; checksum='41ed9a86bf92ae6580e0a31281f65a1b1d867c0cc68d5346e2ae128dddfa6a7d' ;;
    'anstyle-parse-0.2.0.crate') dir='anstyle-parse-0.2.0'; checksum='e765fd216e48e067936442276d1d57399e37bce53c264d6fefbe298080cb57ee' ;;
    'anstyle-query-1.0.0.crate') dir='anstyle-query-1.0.0'; checksum='5ca11d4be1bab0c8bc8734a9aa7bf4ee8316d462a08c6ac5052f888fef5b494b' ;;
    'anstyle-wincon-1.0.0.crate') dir='anstyle-wincon-1.0.0'; checksum='4bcd8291a340dd8ac70e18878bc4501dd7b4ff970cfa21c207d36ece51ea88fd' ;;
    'ariadne-0.2.0.crate') dir='ariadne-0.2.0'; checksum='367fd0ad87307588d087544707bc5fbf4805ded96c7db922b70d368fa1cb5702' ;;
    'autocfg-1.1.0.crate') dir='autocfg-1.1.0'; checksum='d468802bab17cbc0cc575e9b053f41e72aa36bfa6b7f55e3529ffa43161b97fa' ;;
    'bitflags-1.3.2.crate') dir='bitflags-1.3.2'; checksum='bef38d45163c2f1dde094a7dfd33ccf595c92905c8f8f4fdc18d06fb1037718a' ;;
    'cc-1.0.79.crate') dir='cc-1.0.79'; checksum='50d30906286121d95be3d479533b458f87493b30a4b5f79a607db8f5d11aa91f' ;;
    'cfg-if-1.0.0.crate') dir='cfg-if-1.0.0'; checksum='baf1de4339761588bc0619e3cbc0120ee582ebb74b53b4efbf79117bd2da40fd' ;;
    'clap-4.2.3.crate') dir='clap-4.2.3'; checksum='49f9152d70e42172fdb87de2efd7327160beee37886027cf86f30a233d5b30b4' ;;
    'clap_builder-4.2.3.crate') dir='clap_builder-4.2.3'; checksum='e067b220911598876eb55d52725ddcc201ffe3f0904018195973bc5b012ea2ca' ;;
    'clap_derive-4.2.0.crate') dir='clap_derive-4.2.0'; checksum='3f9644cd56d6b87dbe899ef8b053e331c0637664e9e21a33dfcdc36093f5c5c4' ;;
    'clap_lex-0.4.1.crate') dir='clap_lex-0.4.1'; checksum='8a2dd5a6fe8c6e3502f568a6353e5273bbb15193ad9a89e457b9970798efbea1' ;;
    'colorchoice-1.0.0.crate') dir='colorchoice-1.0.0'; checksum='acbf1af155f9b9ef647e42cdc158db4b64a1b61f743629225fde6f3e0be2a7c7' ;;
    'console-0.15.5.crate') dir='console-0.15.5'; checksum='c3d79fbe8970a77e3e34151cc13d3b3e248aa0faaecb9f6091fa07ebefe5ad60' ;;
    'crossbeam-channel-0.5.8.crate') dir='crossbeam-channel-0.5.8'; checksum='a33c2bf77f2df06183c3aa30d1e96c0695a313d4f9c453cc3762a6db39f99200' ;;
    'crossbeam-deque-0.8.3.crate') dir='crossbeam-deque-0.8.3'; checksum='ce6fd6f855243022dcecf8702fef0c297d4338e226845fe067f6341ad9fa0cef' ;;
    'crossbeam-epoch-0.9.14.crate') dir='crossbeam-epoch-0.9.14'; checksum='46bd5f3f85273295a9d14aedfb86f6aadbff6d8f5295c4a9edb08e819dcf5695' ;;
    'crossbeam-utils-0.8.15.crate') dir='crossbeam-utils-0.8.15'; checksum='3c063cd8cc95f5c377ed0d4b49a4b21f632396ff690e8470c29b3359b346984b' ;;
    'difflib-0.4.0.crate') dir='difflib-0.4.0'; checksum='6184e33543162437515c2e2b48714794e37845ec9851711914eec9d308f6ebe8' ;;
    'either-1.8.1.crate') dir='either-1.8.1'; checksum='7fcaabb2fef8c910e7f4c7ce9f67a1283a1715879a7c230ca9d6d1ae31f16d91' ;;
    'encode_unicode-0.3.6.crate') dir='encode_unicode-0.3.6'; checksum='a357d28ed41a50f9c765dbfe56cbc04a64e53e5fc58ba79fbc34c10ef3df831f' ;;
    'errno-0.3.1.crate') dir='errno-0.3.1'; checksum='4bcfec3a70f97c962c307b2d2c56e358cf1d00b558d74262b5f929ee8cc7e73a' ;;
    'errno-dragonfly-0.1.2.crate') dir='errno-dragonfly-0.1.2'; checksum='aa68f1b12764fab894d2755d2518754e71b4fd80ecfb822714a1206c2aab39bf' ;;
    'float-cmp-0.9.0.crate') dir='float-cmp-0.9.0'; checksum='98de4bbd547a563b716d8dfa9aad1cb19bfab00f4fa09a6a4ed21dbcf44ce9c4' ;;
    'heck-0.4.1.crate') dir='heck-0.4.1'; checksum='95505c38b4572b2d910cecb0281560f54b440a19336cbbcb27bf6ce6adc6f5a8' ;;
    'hermit-abi-0.2.6.crate') dir='hermit-abi-0.2.6'; checksum='ee512640fe35acbfb4bb779db6f0d80704c2cacfa2e39b601ef3e3f47d1ae4c7' ;;
    'hermit-abi-0.3.1.crate') dir='hermit-abi-0.3.1'; checksum='fed44880c466736ef9a5c5b5facefb5ed0785676d0c02d612db14e54f0d84286' ;;
    'indicatif-0.17.3.crate') dir='indicatif-0.17.3'; checksum='cef509aa9bc73864d6756f0d34d35504af3cf0844373afe9b8669a5b8005a729' ;;
    'io-lifetimes-1.0.10.crate') dir='io-lifetimes-1.0.10'; checksum='9c66c74d2ae7e79a5a8f7ac924adbe38ee42a859c6539ad869eb51f0b52dc220' ;;
    'is-terminal-0.4.7.crate') dir='is-terminal-0.4.7'; checksum='adcf93614601c8129ddf72e2d5633df827ba6551541c6d8c59520a371475be1f' ;;
    'itertools-0.10.5.crate') dir='itertools-0.10.5'; checksum='b0fd2260e829bddf4cb6ea802289de2f86d6a7a690192fbe91b3f46e0f2c8473' ;;
    'itoa-1.0.6.crate') dir='itoa-1.0.6'; checksum='453ad9f582a441959e5f0d088b02ce04cfe8d51a8eaf077f12ac6d3e94164ca6' ;;
    'lazy_static-1.4.0.crate') dir='lazy_static-1.4.0'; checksum='e2abad23fbc42b3700f2f279844dc832adb2b2eb069b2df918f455c4e18cc646' ;;
    'libc-0.2.141.crate') dir='libc-0.2.141'; checksum='3304a64d199bb964be99741b7a14d26972741915b3649639149b2479bb46f4b5' ;;
    'linux-raw-sys-0.3.2.crate') dir='linux-raw-sys-0.3.2'; checksum='3f508063cc7bb32987c71511216bd5a32be15bccb6a80b52df8b9d7f01fc3aa2' ;;
    'memchr-2.5.0.crate') dir='memchr-2.5.0'; checksum='2dffe52ecf27772e601905b7522cb4ef790d2cc203488bbd0e2fe85fcb74566d' ;;
    'memoffset-0.8.0.crate') dir='memoffset-0.8.0'; checksum='d61c719bcfbcf5d62b3a09efa6088de8c54bc0bfcd3ea7ae39fcc186108b8de1' ;;
    'normalize-line-endings-0.3.0.crate') dir='normalize-line-endings-0.3.0'; checksum='61807f77802ff30975e01f4f071c8ba10c022052f98b3294119f3e615d13e5be' ;;
    'num-traits-0.2.15.crate') dir='num-traits-0.2.15'; checksum='578ede34cf02f8924ab9447f50c28075b4d3e5b269972345e7e0372b38c6cdcd' ;;
    'num_cpus-1.15.0.crate') dir='num_cpus-1.15.0'; checksum='0fac9e2da13b5eb447a6ce3d392f23a29d8694bff781bf03a16cd9ac8697593b' ;;
    'number_prefix-0.4.0.crate') dir='number_prefix-0.4.0'; checksum='830b246a0e5f20af87141b25c173cd1b609bd7779a4617d6ec582abaf90870f3' ;;
    'once_cell-1.17.1.crate') dir='once_cell-1.17.1'; checksum='b7e5500299e16ebb147ae15a00a942af264cf3688f47923b8fc2cd5858f23ad3' ;;
    'portable-atomic-0.3.19.crate') dir='portable-atomic-0.3.19'; checksum='26f6a7b87c2e435a3241addceeeff740ff8b7e76b74c13bf9acb17fa454ea00b' ;;
    'predicates-3.0.3.crate') dir='predicates-3.0.3'; checksum='09963355b9f467184c04017ced4a2ba2d75cbcb4e7462690d388233253d4b1a9' ;;
    'predicates-core-1.0.6.crate') dir='predicates-core-1.0.6'; checksum='b794032607612e7abeb4db69adb4e33590fa6cf1149e95fd7cb00e634b92f174' ;;
    'proc-macro2-1.0.56.crate') dir='proc-macro2-1.0.56'; checksum='2b63bdb0cd06f1f4dedf69b254734f9b45af66e4a031e42a7480257d9898b435' ;;
    'quote-1.0.26.crate') dir='quote-1.0.26'; checksum='4424af4bf778aae2051a77b60283332f386554255d722233d09fbfc7e30da2fc' ;;
    'rayon-1.7.0.crate') dir='rayon-1.7.0'; checksum='1d2df5196e37bcc87abebc0053e20787d73847bb33134a69841207dd0a47f03b' ;;
    'rayon-core-1.11.0.crate') dir='rayon-core-1.11.0'; checksum='4b8f95bd6966f5c87776639160a66bd8ab9895d9d4ab01ddba9fc60661aebe8d' ;;
    'regex-1.7.3.crate') dir='regex-1.7.3'; checksum='8b1f693b24f6ac912f4893ef08244d70b6067480d2f1a46e950c9691e6749d1d' ;;
    'regex-syntax-0.6.29.crate') dir='regex-syntax-0.6.29'; checksum='f162c6dd7b008981e4d40210aca20b4bd0f9b60ca9271061b07f78537722f2e1' ;;
    'rustix-0.37.12.crate') dir='rustix-0.37.12'; checksum='722529a737f5a942fdbac3a46cee213053196737c5eaa3386d52e85b786f2659' ;;
    'ryu-1.0.13.crate') dir='ryu-1.0.13'; checksum='f91339c0467de62360649f8d3e185ca8de4224ff281f66000de5eb2a77a79041' ;;
    'same-file-1.0.6.crate') dir='same-file-1.0.6'; checksum='93fc1dc3aaa9bfed95e02e6eadabb4baf7e3078b0bd1b4d7b6b0b68378900502' ;;
    'scopeguard-1.1.0.crate') dir='scopeguard-1.1.0'; checksum='d29ab0c6d3fc0ee92fe66e2d99f700eab17a8d57d1c1d3b748380fb20baa78cd' ;;
    'serde-1.0.160.crate') dir='serde-1.0.160'; checksum='bb2f3770c8bce3bcda7e149193a069a0f4365bda1fa5cd88e03bca26afc1216c' ;;
    'serde_derive-1.0.160.crate') dir='serde_derive-1.0.160'; checksum='291a097c63d8497e00160b166a967a4a79c64f3facdd01cbd7502231688d77df' ;;
    'serde_json-1.0.96.crate') dir='serde_json-1.0.96'; checksum='057d394a50403bcac12672b2b18fb387ab6d289d957dab67dd201875391e52f1' ;;
    'strsim-0.10.0.crate') dir='strsim-0.10.0'; checksum='73473c0e59e6d5812c5dfe2a064a6444949f089e20eec9a2e5506596494e4623' ;;
    'syn-2.0.15.crate') dir='syn-2.0.15'; checksum='a34fcf3e8b60f57e6a14301a2e916d323af98b0ea63c599441eec8558660c822' ;;
    'tree-sitter-0.20.10.crate') dir='tree-sitter-0.20.10'; checksum='e747b1f9b7b931ed39a548c1fae149101497de3c1fc8d9e18c62c1a66c683d3d' ;;
    'tree-sitter-nix-0.0.1.crate') dir='tree-sitter-nix-0.0.1'; checksum='ae8c93b7dd2afcd9667daae048135be9ee268e9e3900f4d7d0556a63ec5336b1' ;;
    'tree-sitter-traversal-0.1.2.crate') dir='tree-sitter-traversal-0.1.2'; checksum='df8a158225e4a4d8505f071340bba9edd109b23f01b70540dccb7c799868f307' ;;
    'unicode-ident-1.0.8.crate') dir='unicode-ident-1.0.8'; checksum='e5464a87b239f13a63a501f2701565754bae92d243d4bb7eb12f6d57d2269bf4' ;;
    'unicode-width-0.1.10.crate') dir='unicode-width-0.1.10'; checksum='c0edd1e5b14653f783770bce4a4dabb4a5108a5370a5f5d8cfe8710c361f6c8b' ;;
    'utf8parse-0.2.1.crate') dir='utf8parse-0.2.1'; checksum='711b9620af191e0cdc7468a8d14e709c3dcdb115b36f838e601583af800a370a' ;;
    'walkdir-2.3.3.crate') dir='walkdir-2.3.3'; checksum='36df944cda56c7d8d8b7496af378e6b16de9284591917d307c9b4d313c44e698' ;;
    'winapi-0.3.9.crate') dir='winapi-0.3.9'; checksum='5c839a674fcd7a98952e593242ea400abe93992746761e38641405d28b00f419' ;;
    'winapi-i686-pc-windows-gnu-0.4.0.crate') dir='winapi-i686-pc-windows-gnu-0.4.0'; checksum='ac3b87c63620426dd9b991e5ce0329eff545bccbbb34f3be09ff6fb6ab51b7b6' ;;
    'winapi-util-0.1.5.crate') dir='winapi-util-0.1.5'; checksum='70ec6ce85bb158151cae5e5c87f95a8e97d2c0c4b001223f33a334e3ce5de178' ;;
    'winapi-x86_64-pc-windows-gnu-0.4.0.crate') dir='winapi-x86_64-pc-windows-gnu-0.4.0'; checksum='712e227841d057c1ee1cd2fb22fa7e5a5461ae8e48fa2ca79ec42cfc1931183f' ;;
    'windows-sys-0.42.0.crate') dir='windows-sys-0.42.0'; checksum='5a3e1820f08b8513f676f7ab6c1f99ff312fb97b553d30ff4dd86f9f15728aa7' ;;
    'windows-sys-0.48.0.crate') dir='windows-sys-0.48.0'; checksum='677d2418bec65e3338edb076e806bc1ec15693c5d0104683f2efe857f61056a9' ;;
    'windows-targets-0.48.0.crate') dir='windows-targets-0.48.0'; checksum='7b1eb6f0cd7c80c79759c929114ef071b87354ce476d9d94271031c0497adfd5' ;;
    'windows_aarch64_gnullvm-0.42.2.crate') dir='windows_aarch64_gnullvm-0.42.2'; checksum='597a5118570b68bc08d8d59125332c54f1ba9d9adeedeef5b99b02ba2b0698f8' ;;
    'windows_aarch64_gnullvm-0.48.0.crate') dir='windows_aarch64_gnullvm-0.48.0'; checksum='91ae572e1b79dba883e0d315474df7305d12f569b400fcf90581b06062f7e1bc' ;;
    'windows_aarch64_msvc-0.42.2.crate') dir='windows_aarch64_msvc-0.42.2'; checksum='e08e8864a60f06ef0d0ff4ba04124db8b0fb3be5776a5cd47641e942e58c4d43' ;;
    'windows_aarch64_msvc-0.48.0.crate') dir='windows_aarch64_msvc-0.48.0'; checksum='b2ef27e0d7bdfcfc7b868b317c1d32c641a6fe4629c171b8928c7b08d98d7cf3' ;;
    'windows_i686_gnu-0.42.2.crate') dir='windows_i686_gnu-0.42.2'; checksum='c61d927d8da41da96a81f029489353e68739737d3beca43145c8afec9a31a84f' ;;
    'windows_i686_gnu-0.48.0.crate') dir='windows_i686_gnu-0.48.0'; checksum='622a1962a7db830d6fd0a69683c80a18fda201879f0f447f065a3b7467daa241' ;;
    'windows_i686_msvc-0.42.2.crate') dir='windows_i686_msvc-0.42.2'; checksum='44d840b6ec649f480a41c8d80f9c65108b92d89345dd94027bfe06ac444d1060' ;;
    'windows_i686_msvc-0.48.0.crate') dir='windows_i686_msvc-0.48.0'; checksum='4542c6e364ce21bf45d69fdd2a8e455fa38d316158cfd43b3ac1c5b1b19f8e00' ;;
    'windows_x86_64_gnu-0.42.2.crate') dir='windows_x86_64_gnu-0.42.2'; checksum='8de912b8b8feb55c064867cf047dda097f92d51efad5b491dfb98f6bbb70cb36' ;;
    'windows_x86_64_gnu-0.48.0.crate') dir='windows_x86_64_gnu-0.48.0'; checksum='ca2b8a661f7628cbd23440e50b05d705db3686f894fc9580820623656af974b1' ;;
    'windows_x86_64_gnullvm-0.42.2.crate') dir='windows_x86_64_gnullvm-0.42.2'; checksum='26d41b46a36d453748aedef1486d5c7a85db22e56aff34643984ea85514e94a3' ;;
    'windows_x86_64_gnullvm-0.48.0.crate') dir='windows_x86_64_gnullvm-0.48.0'; checksum='7896dbc1f41e08872e9d5e8f8baa8fdd2677f29468c4e156210174edc7f7b953' ;;
    'windows_x86_64_msvc-0.42.2.crate') dir='windows_x86_64_msvc-0.42.2'; checksum='9aec5da331524158c6d1a4ac0ab1541149c0b9505fde06423b02f5ef0106b9f0' ;;
    'windows_x86_64_msvc-0.48.0.crate') dir='windows_x86_64_msvc-0.48.0'; checksum='1a515f5799fe4961cb532f983ce2b23082366b898e52ffbce459c86f67c8378a' ;;
    'yansi-0.5.1.crate') dir='yansi-0.5.1'; checksum='09041cd90cf85f7f8b2df60c646f853b7f535ce68f85244eb6731cf89fa498ec' ;;
    *) echo "unexpected crates.io source: $name" >&2; exit 1 ;;
  esac
  tar xf "$path" -C vendor
  printf '{"files":{},"package":"%s"}\n' "$checksum" > "vendor/$dir/.cargo-checksum.json"
done
cat > .cargo/config.toml <<'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF
cargo build --release --offline'''
  )
)

nix_nixpkgs_lint = package(
  name='nixpkgs-lint',
  version='0.3.0',
  source=origin(
    name='source',
    sha256='1f0xazaz4v8b7mvq56wnww4y9h3zar37lgyvwdk9y455iqrmcmd3',
    url='https://github.com/nix-community/nixpkgs-lint/archive/v0.3.0.tar.gz',
    recursive=True,
    directory=True,
  ),
  build_system=cargo_build_system,
  phases=cargo_build_system.phases.replace('build', (_BUILD,)),
  sources=(
    origin(
      name='aho-corasick-0.7.20.crate',
      sha256='1b3if3nav4qzgjz9bf75b2cv2h2yisrqfs0np70i38kgz4cn94yc',
      url='https://static.crates.io/crates/aho-corasick/aho-corasick-0.7.20.crate',
    ),
    origin(
      name='anstream-0.3.0.crate',
      sha256='0wbkjbadikzg2y7kk1gmfpcssgjy00h8ppv8h8mbq6j7a9vrlmwy',
      url='https://static.crates.io/crates/anstream/anstream-0.3.0.crate',
    ),
    origin(
      name='anstyle-1.0.0.crate',
      sha256='0zbazbfqs4mfw93573f61iy8c78vbbv824m3w206bbljpy39mva1',
      url='https://static.crates.io/crates/anstyle/anstyle-1.0.0.crate',
    ),
    origin(
      name='anstyle-parse-0.2.0.crate',
      sha256='1vjprf080adyxxpls9iwwny3g7irawfns9s2cj9ngq28dqhzsrg7',
      url='https://static.crates.io/crates/anstyle-parse/anstyle-parse-0.2.0.crate',
    ),
    origin(
      name='anstyle-query-1.0.0.crate',
      sha256='0js9bgpqz21g0p2nm350cba1d0zfyixsma9lhyycic5sw55iv8aw',
      url='https://static.crates.io/crates/anstyle-query/anstyle-query-1.0.0.crate',
    ),
    origin(
      name='anstyle-wincon-1.0.0.crate',
      sha256='1zc8x98wwvnk0z123yhcjzzv9mqxa328p1qq1v3qmpa0lf8q5kab',
      url='https://static.crates.io/crates/anstyle-wincon/anstyle-wincon-1.0.0.crate',
    ),
    origin(
      name='ariadne-0.2.0.crate',
      sha256='00jprfhqydhdnwibjzbcv7g0aj5zbyy0fislhz88hx9hhynx0zrn',
      url='https://static.crates.io/crates/ariadne/ariadne-0.2.0.crate',
    ),
    origin(
      name='autocfg-1.1.0.crate',
      sha256='1ylp3cb47ylzabimazvbz9ms6ap784zhb6syaz6c1jqpmcmq0s6l',
      url='https://static.crates.io/crates/autocfg/autocfg-1.1.0.crate',
    ),
    origin(
      name='bitflags-1.3.2.crate',
      sha256='12ki6w8gn1ldq7yz9y680llwk5gmrhrzszaa17g1sbrw2r2qvwxy',
      url='https://static.crates.io/crates/bitflags/bitflags-1.3.2.crate',
    ),
    origin(
      name='cc-1.0.79.crate',
      sha256='07x93b8zbf3xc2dggdd460xlk1wg8lxm6yflwddxj8b15030klsh',
      url='https://static.crates.io/crates/cc/cc-1.0.79.crate',
    ),
    origin(
      name='cfg-if-1.0.0.crate',
      sha256='1za0vb97n4brpzpv8lsbnzmq5r8f2b0cpqqr0sy8h5bn751xxwds',
      url='https://static.crates.io/crates/cfg-if/cfg-if-1.0.0.crate',
    ),
    origin(
      name='clap-4.2.3.crate',
      sha256='1d1hbcyj62pkhv7jfq486zpbwq3i6bbyzqkxp3yp48g4f0nibya9',
      url='https://static.crates.io/crates/clap/clap-4.2.3.crate',
    ),
    origin(
      name='clap_builder-4.2.3.crate',
      sha256='1jm25q0mpg3kb4cihh4hy3izy0f2vifp4ljxnmp8g60mj4hb4rz0',
      url='https://static.crates.io/crates/clap_builder/clap_builder-4.2.3.crate',
    ),
    origin(
      name='clap_derive-4.2.0.crate',
      sha256='1i65yn9n1hydvwrimqp9civ67h1iwd9v1y4yi6z7vf6nav6l95iz',
      url='https://static.crates.io/crates/clap_derive/clap_derive-4.2.0.crate',
    ),
    origin(
      name='clap_lex-0.4.1.crate',
      sha256='18dyxyc0g5xrazj8k6mdjd8v3fvka8z3b9k8yl13avlczskdabca',
      url='https://static.crates.io/crates/clap_lex/clap_lex-0.4.1.crate',
    ),
    origin(
      name='colorchoice-1.0.0.crate',
      sha256='1ix7w85kwvyybwi2jdkl3yva2r2bvdcc3ka2grjfzfgrapqimgxc',
      url='https://static.crates.io/crates/colorchoice/colorchoice-1.0.0.crate',
    ),
    origin(
      name='console-0.15.5.crate',
      sha256='0q5dwppyn1zsj5h9zjxfzah8l91y7cyw270m6hz7x9vhi6z9zmy3',
      url='https://static.crates.io/crates/console/console-0.15.5.crate',
    ),
    origin(
      name='crossbeam-channel-0.5.8.crate',
      sha256='004jz4wxp9k26z657i7rsh9s7586dklx2c5aqf1n3w1dgzvjng53',
      url='https://static.crates.io/crates/crossbeam-channel/crossbeam-channel-0.5.8.crate',
    ),
    origin(
      name='crossbeam-deque-0.8.3.crate',
      sha256='1vqczbcild7nczh5z116w8w46z991kpjyw7qxkf24c14apwdcvyf',
      url='https://static.crates.io/crates/crossbeam-deque/crossbeam-deque-0.8.3.crate',
    ),
    origin(
      name='crossbeam-epoch-0.9.14.crate',
      sha256='15anryfq33mhxnlw95ajixnzznxays3gpvaas6lraci7hlzmzga6',
      url='https://static.crates.io/crates/crossbeam-epoch/crossbeam-epoch-0.9.14.crate',
    ),
    origin(
      name='crossbeam-utils-0.8.15.crate',
      sha256='0jwq8srmjcwvq9q883k9zyb26qqznaj4jjqdxmvw7xcmrkc3q1iw',
      url='https://static.crates.io/crates/crossbeam-utils/crossbeam-utils-0.8.15.crate',
    ),
    origin(
      name='difflib-0.4.0.crate',
      sha256='1s7byq4d7jgf2hcp2lcqxi2piqwl8xqlharfbi8kf90n8csy7131',
      url='https://static.crates.io/crates/difflib/difflib-0.4.0.crate',
    ),
    origin(
      name='either-1.8.1.crate',
      sha256='14bdy4qsxlfnm4626z4shwaiffi8l5krzkn7ykki1jgqzsrapjkz',
      url='https://static.crates.io/crates/either/either-1.8.1.crate',
    ),
    origin(
      name='encode_unicode-0.3.6.crate',
      sha256='07w3vzrhxh9lpjgsg2y5bwzfar2aq35mdznvcp3zjl0ssj7d4mx3',
      url='https://static.crates.io/crates/encode_unicode/encode_unicode-0.3.6.crate',
    ),
    origin(
      name='errno-0.3.1.crate',
      sha256='0fp7qy6fwagrnmi45msqnl01vksqwdb2qbbv60n9cz7rf0xfrksb',
      url='https://static.crates.io/crates/errno/errno-0.3.1.crate',
    ),
    origin(
      name='errno-dragonfly-0.1.2.crate',
      sha256='1grrmcm6q8512hkq5yzch3yv8wafflc2apbmsaabiyk44yqz2s5a',
      url='https://static.crates.io/crates/errno-dragonfly/errno-dragonfly-0.1.2.crate',
    ),
    origin(
      name='float-cmp-0.9.0.crate',
      sha256='1i799ksbq7fj9rm9m82g1yqgm6xi3jnrmylddmqknmksajylpplq',
      url='https://static.crates.io/crates/float-cmp/float-cmp-0.9.0.crate',
    ),
    origin(
      name='heck-0.4.1.crate',
      sha256='1a7mqsnycv5z4z5vnv1k34548jzmc0ajic7c1j8jsaspnhw5ql4m',
      url='https://static.crates.io/crates/heck/heck-0.4.1.crate',
    ),
    origin(
      name='hermit-abi-0.2.6.crate',
      sha256='1iz439yz9qzk3rh9pqx2rz5c4107v3qbd7bppfsbzb1mzr02clgf',
      url='https://static.crates.io/crates/hermit-abi/hermit-abi-0.2.6.crate',
    ),
    origin(
      name='hermit-abi-0.3.1.crate',
      sha256='11j2v3q58kmi5mhjvh6hfrb7il2yzg7gmdf5lpwnwwv6qj04im7y',
      url='https://static.crates.io/crates/hermit-abi/hermit-abi-0.3.1.crate',
    ),
    origin(
      name='indicatif-0.17.3.crate',
      sha256='0ad70n05p6k6p3lsyws3hkq3rbq4ap9k83bgfpb68f67kfm0kxff',
      url='https://static.crates.io/crates/indicatif/indicatif-0.17.3.crate',
    ),
    origin(
      name='io-lifetimes-1.0.10.crate',
      sha256='08625nsz0lgbd7c9lly6b6l45viqpsnj9jbsixd9mrz7596wfrlw',
      url='https://static.crates.io/crates/io-lifetimes/io-lifetimes-1.0.10.crate',
    ),
    origin(
      name='is-terminal-0.4.7.crate',
      sha256='07xyfla3f2jjb666s72la5jvl9zq7mixbqkjvyfi5j018rhr7kxd',
      url='https://static.crates.io/crates/is-terminal/is-terminal-0.4.7.crate',
    ),
    origin(
      name='itertools-0.10.5.crate',
      sha256='0ww45h7nxx5kj6z2y6chlskxd1igvs4j507anr6dzg99x1h25zdh',
      url='https://static.crates.io/crates/itertools/itertools-0.10.5.crate',
    ),
    origin(
      name='itoa-1.0.6.crate',
      sha256='19jc2sa3wvdc29zhgbwf3bayikq4rq18n20dbyg9ahd4hbsxjfj5',
      url='https://static.crates.io/crates/itoa/itoa-1.0.6.crate',
    ),
    origin(
      name='lazy_static-1.4.0.crate',
      sha256='0in6ikhw8mgl33wjv6q6xfrb5b9jr16q8ygjy803fay4zcisvaz2',
      url='https://static.crates.io/crates/lazy_static/lazy_static-1.4.0.crate',
    ),
    origin(
      name='libc-0.2.141.crate',
      sha256='1dgl8sxpj94v2hwrcr5k2lcp8wk9s8a7l6vlk6z69fcv356sc11k',
      url='https://static.crates.io/crates/libc/libc-0.2.141.crate',
    ),
    origin(
      name='linux-raw-sys-0.3.2.crate',
      sha256='18iszh0pz7cbvx90pa5nridy2ax3smmj248mqy3jkcvvriiq0l1z',
      url='https://static.crates.io/crates/linux-raw-sys/linux-raw-sys-0.3.2.crate',
    ),
    origin(
      name='memchr-2.5.0.crate',
      sha256='0vanfk5mzs1g1syqnj03q8n0syggnhn55dq535h2wxr7rwpfbzrd',
      url='https://static.crates.io/crates/memchr/memchr-2.5.0.crate',
    ),
    origin(
      name='memoffset-0.8.0.crate',
      sha256='1qcdic88dhgw76pafgndpz04pig8il4advq978mxdxdwrydp276n',
      url='https://static.crates.io/crates/memoffset/memoffset-0.8.0.crate',
    ),
    origin(
      name='normalize-line-endings-0.3.0.crate',
      sha256='1gp52dfn2glz26a352zra8h04351icf0fkqzw1shkwrgh1vpz031',
      url='https://static.crates.io/crates/normalize-line-endings/normalize-line-endings-0.3.0.crate',
    ),
    origin(
      name='num-traits-0.2.15.crate',
      sha256='1kfdqqw2ndz0wx2j75v9nbjx7d3mh3150zs4p5595y02rwsdx3jp',
      url='https://static.crates.io/crates/num-traits/num-traits-0.2.15.crate',
    ),
    origin(
      name='num_cpus-1.15.0.crate',
      sha256='0fsrjy3arnbcl41vz0gppya8d7d24cpkjgfflr3v8pivl4nrxb0g',
      url='https://static.crates.io/crates/num_cpus/num_cpus-1.15.0.crate',
    ),
    origin(
      name='number_prefix-0.4.0.crate',
      sha256='1wvh13wvlajqxkb1filsfzbrnq0vrmrw298v2j3sy82z1rm282w3',
      url='https://static.crates.io/crates/number_prefix/number_prefix-0.4.0.crate',
    ),
    origin(
      name='once_cell-1.17.1.crate',
      sha256='1lrsy9c5ikf2iwxr4iwgd3rlq9mg8alh0np1g8abnvp1k4151rdp',
      url='https://static.crates.io/crates/once_cell/once_cell-1.17.1.crate',
    ),
    origin(
      name='portable-atomic-0.3.19.crate',
      sha256='02x09r2zl5ybkazi6k5pfrz8pzs0yzpyxp5d84r5lhrfgjwagxi6',
      url='https://static.crates.io/crates/portable-atomic/portable-atomic-0.3.19.crate',
    ),
    origin(
      name='predicates-3.0.3.crate',
      sha256='1adisi9k48w8sf82cip7njy5rmx25d5fsz010i61hrzlp5ak75h9',
      url='https://static.crates.io/crates/predicates/predicates-3.0.3.crate',
    ),
    origin(
      name='predicates-core-1.0.6.crate',
      sha256='0x7ij95n63mhgkyrb7hly5ngm41mwfsassfvnjz7lbk10wk0755p',
      url='https://static.crates.io/crates/predicates-core/predicates-core-1.0.6.crate',
    ),
    origin(
      name='proc-macro2-1.0.56.crate',
      sha256='0ddlk2c7s9c0fhmf8cd0wikayicv9xrm9ck9vzgg9w86rnqbsqrb',
      url='https://static.crates.io/crates/proc-macro2/proc-macro2-1.0.56.crate',
    ),
    origin(
      name='quote-1.0.26.crate',
      sha256='1z521piwggwzs0rj4wjx4ma6af1g6f1h5dkp382y5akqyx5sy924',
      url='https://static.crates.io/crates/quote/quote-1.0.26.crate',
    ),
    origin(
      name='rayon-1.7.0.crate',
      sha256='0fzh8w5ds1qjhilll4rkpd3kimw70zi5605wprxcig1pdqczab8x',
      url='https://static.crates.io/crates/rayon/rayon-1.7.0.crate',
    ),
    origin(
      name='rayon-core-1.11.0.crate',
      sha256='13dymrhhdilzpbfh3aylv6ariayqdfk614b3frvwixb6d6yrb3sb',
      url='https://static.crates.io/crates/rayon-core/rayon-core-1.11.0.crate',
    ),
    origin(
      name='regex-1.7.3.crate',
      sha256='07cxfkk935hcjmpa9wfjh1s0ddkh9lj0ivwk90pr3b7n4hxnj7wb',
      url='https://static.crates.io/crates/regex/regex-1.7.3.crate',
    ),
    origin(
      name='regex-syntax-0.6.29.crate',
      sha256='1qgj49vm6y3zn1hi09x91jvgkl2b1fiaq402skj83280ggfwcqpi',
      url='https://static.crates.io/crates/regex-syntax/regex-syntax-0.6.29.crate',
    ),
    origin(
      name='rustix-0.37.12.crate',
      sha256='0n96dxw5ps2jdlwa7sn56xkijlrh47p6r963pbyl5agm6ykjj9bj',
      url='https://static.crates.io/crates/rustix/rustix-0.37.12.crate',
    ),
    origin(
      name='ryu-1.0.13.crate',
      sha256='0hchlxvjmsz51l06c7r8zwj45pm8bhc3x3czcih27rkx8v03j4zr',
      url='https://static.crates.io/crates/ryu/ryu-1.0.13.crate',
    ),
    origin(
      name='same-file-1.0.6.crate',
      sha256='00h5j1w87dmhnvbv9l8bic3y7xxsnjmssvifw2ayvgx9mb1ivz4k',
      url='https://static.crates.io/crates/same-file/same-file-1.0.6.crate',
    ),
    origin(
      name='scopeguard-1.1.0.crate',
      sha256='1kbqm85v43rq92vx7hfiay6pmcga03vrjbbfwqpyj3pwsg3b16nj',
      url='https://static.crates.io/crates/scopeguard/scopeguard-1.1.0.crate',
    ),
    origin(
      name='serde-1.0.160.crate',
      sha256='0v11q6pjdjivw24cv98zv9dkdx50d6h9748lgvdbrqxwr1q3fbxv',
      url='https://static.crates.io/crates/serde/serde-1.0.160.crate',
    ),
    origin(
      name='serde_derive-1.0.160.crate',
      sha256='1pvpiml328jhsz5h3pdc7x7wcyaagab6l5hb2q07wjfqcdy0j6i9',
      url='https://static.crates.io/crates/serde_derive/serde_derive-1.0.160.crate',
    ),
    origin(
      name='serde_json-1.0.96.crate',
      sha256='1waj3qwpa610vmksnzcmkll6vaw7nf7v3ckj4v0wlfs0a153jz85',
      url='https://static.crates.io/crates/serde_json/serde_json-1.0.96.crate',
    ),
    origin(
      name='strsim-0.10.0.crate',
      sha256='08s69r4rcrahwnickvi0kq49z524ci50capybln83mg6b473qivk',
      url='https://static.crates.io/crates/strsim/strsim-0.10.0.crate',
    ),
    origin(
      name='syn-2.0.15.crate',
      sha256='08n8c235bj7f86a5jg561s5zjfijdn8jw6ih2im7xxb0iczcykx3',
      url='https://static.crates.io/crates/syn/syn-2.0.15.crate',
    ),
    origin(
      name='tree-sitter-0.20.10.crate',
      sha256='0g9xd1nadhb2ikhxkj0z7kg9f50h97hzmha8llwyscdrnzwv2iz7',
      url='https://static.crates.io/crates/tree-sitter/tree-sitter-0.20.10.crate',
    ),
    origin(
      name='tree-sitter-nix-0.0.1.crate',
      sha256='1c9nagn66sjms3bz801rks72dvp9bc9liq5agmkdkz1avnvr735f',
      url='https://static.crates.io/crates/tree-sitter-nix/tree-sitter-nix-0.0.1.crate',
    ),
    origin(
      name='tree-sitter-traversal-0.1.2.crate',
      sha256='01zkd2c7jz6bvi00bdq17yr0klgdm6xl04q7bx8di9744n11b2nz',
      url='https://static.crates.io/crates/tree-sitter-traversal/tree-sitter-traversal-0.1.2.crate',
    ),
    origin(
      name='unicode-ident-1.0.8.crate',
      sha256='1x4v4v95fv9gn5zbpm23sa9awjvmclap1wh1lmikmw9rna3llip5',
      url='https://static.crates.io/crates/unicode-ident/unicode-ident-1.0.8.crate',
    ),
    origin(
      name='unicode-width-0.1.10.crate',
      sha256='12vc3wv0qwg8rzcgb9bhaf5119dlmd6lmkhbfy1zfls6n7jx3vf0',
      url='https://static.crates.io/crates/unicode-width/unicode-width-0.1.10.crate',
    ),
    origin(
      name='utf8parse-0.2.1.crate',
      sha256='02ip1a0az0qmc2786vxk2nqwsgcwf17d3a38fkf0q7hrmwh9c6vi',
      url='https://static.crates.io/crates/utf8parse/utf8parse-0.2.1.crate',
    ),
    origin(
      name='walkdir-2.3.3.crate',
      sha256='16768hy32kcvghq7v4ci8llfjvdiwrwg6sj9nzcdiisnv9699prn',
      url='https://static.crates.io/crates/walkdir/walkdir-2.3.3.crate',
    ),
    origin(
      name='winapi-0.3.9.crate',
      sha256='06gl025x418lchw1wxj64ycr7gha83m44cjr5sarhynd9xkrm0sw',
      url='https://static.crates.io/crates/winapi/winapi-0.3.9.crate',
    ),
    origin(
      name='winapi-i686-pc-windows-gnu-0.4.0.crate',
      sha256='1dmpa6mvcvzz16zg6d5vrfy4bxgg541wxrcip7cnshi06v38ffxc',
      url='https://static.crates.io/crates/winapi-i686-pc-windows-gnu/winapi-i686-pc-windows-gnu-0.4.0.crate',
    ),
    origin(
      name='winapi-util-0.1.5.crate',
      sha256='0y71bp7f6d536czj40dhqk0d55wfbbwqfp2ymqf1an5ibgl6rv3h',
      url='https://static.crates.io/crates/winapi-util/winapi-util-0.1.5.crate',
    ),
    origin(
      name='winapi-x86_64-pc-windows-gnu-0.4.0.crate',
      sha256='0gqq64czqb64kskjryj8isp62m2sgvx25yyj3kpc2myh85w24bki',
      url='https://static.crates.io/crates/winapi-x86_64-pc-windows-gnu/winapi-x86_64-pc-windows-gnu-0.4.0.crate',
    ),
    origin(
      name='windows-sys-0.42.0.crate',
      sha256='19waf8aryvyq9pzk0gamgfwjycgzk4gnrazpfvv171cby0h1hgjs',
      url='https://static.crates.io/crates/windows-sys/windows-sys-0.42.0.crate',
    ),
    origin(
      name='windows-sys-0.48.0.crate',
      sha256='1aan23v5gs7gya1lc46hqn9mdh8yph3fhxmhxlw36pn6pqc28zb7',
      url='https://static.crates.io/crates/windows-sys/windows-sys-0.48.0.crate',
    ),
    origin(
      name='windows-targets-0.48.0.crate',
      sha256='1mfzg94w0c8h4ya9sva7rra77f3iy1712af9b6bwg03wrpqbc7kv',
      url='https://static.crates.io/crates/windows-targets/windows-targets-0.48.0.crate',
    ),
    origin(
      name='windows_aarch64_gnullvm-0.42.2.crate',
      sha256='1y4q0qmvl0lvp7syxvfykafvmwal5hrjb4fmv04bqs0bawc52yjr',
      url='https://static.crates.io/crates/windows_aarch64_gnullvm/windows_aarch64_gnullvm-0.42.2.crate',
    ),
    origin(
      name='windows_aarch64_gnullvm-0.48.0.crate',
      sha256='1g71yxi61c410pwzq05ld7si4p9hyx6lf5fkw21sinvr3cp5gbli',
      url='https://static.crates.io/crates/windows_aarch64_gnullvm/windows_aarch64_gnullvm-0.48.0.crate',
    ),
    origin(
      name='windows_aarch64_msvc-0.42.2.crate',
      sha256='0hsdikjl5sa1fva5qskpwlxzpc5q9l909fpl1w6yy1hglrj8i3p0',
      url='https://static.crates.io/crates/windows_aarch64_msvc/windows_aarch64_msvc-0.42.2.crate',
    ),
    origin(
      name='windows_aarch64_msvc-0.48.0.crate',
      sha256='1wvwipchhywcjaw73h998vzachf668fpqccbhrxzrz5xszh2gvxj',
      url='https://static.crates.io/crates/windows_aarch64_msvc/windows_aarch64_msvc-0.48.0.crate',
    ),
    origin(
      name='windows_i686_gnu-0.42.2.crate',
      sha256='0kx866dfrby88lqs9v1vgmrkk1z6af9lhaghh5maj7d4imyr47f6',
      url='https://static.crates.io/crates/windows_i686_gnu/windows_i686_gnu-0.42.2.crate',
    ),
    origin(
      name='windows_i686_gnu-0.48.0.crate',
      sha256='0hd2v9kp8fss0rzl83wzhw0s5z8q1b4875m6s1phv0yvlxi1jak2',
      url='https://static.crates.io/crates/windows_i686_gnu/windows_i686_gnu-0.48.0.crate',
    ),
    origin(
      name='windows_i686_msvc-0.42.2.crate',
      sha256='0q0h9m2aq1pygc199pa5jgc952qhcnf0zn688454i7v4xjv41n24',
      url='https://static.crates.io/crates/windows_i686_msvc/windows_i686_msvc-0.42.2.crate',
    ),
    origin(
      name='windows_i686_msvc-0.48.0.crate',
      sha256='004fkyqv3if178xx9ksqc4qqv8sz8n72mpczsr2vy8ffckiwchj5',
      url='https://static.crates.io/crates/windows_i686_msvc/windows_i686_msvc-0.48.0.crate',
    ),
    origin(
      name='windows_x86_64_gnu-0.42.2.crate',
      sha256='0dnbf2xnp3xrvy8v9mgs3var4zq9v9yh9kv79035rdgyp2w15scd',
      url='https://static.crates.io/crates/windows_x86_64_gnu/windows_x86_64_gnu-0.42.2.crate',
    ),
    origin(
      name='windows_x86_64_gnu-0.48.0.crate',
      sha256='1cblz5m6a8q6ha09bz4lz233dnq5sw2hpra06k9cna3n3xk8laya',
      url='https://static.crates.io/crates/windows_x86_64_gnu/windows_x86_64_gnu-0.48.0.crate',
    ),
    origin(
      name='windows_x86_64_gnullvm-0.42.2.crate',
      sha256='18wl9r8qbsl475j39zvawlidp1bsbinliwfymr43fibdld31pm16',
      url='https://static.crates.io/crates/windows_x86_64_gnullvm/windows_x86_64_gnullvm-0.42.2.crate',
    ),
    origin(
      name='windows_x86_64_gnullvm-0.48.0.crate',
      sha256='0lxryz3ysx0145bf3i38jkr7f9nxiym8p3syklp8f20yyk0xp5kq',
      url='https://static.crates.io/crates/windows_x86_64_gnullvm/windows_x86_64_gnullvm-0.48.0.crate',
    ),
    origin(
      name='windows_x86_64_msvc-0.42.2.crate',
      sha256='1w5r0q0yzx827d10dpjza2ww0j8iajqhmb54s735hhaj66imvv4s',
      url='https://static.crates.io/crates/windows_x86_64_msvc/windows_x86_64_msvc-0.42.2.crate',
    ),
    origin(
      name='windows_x86_64_msvc-0.48.0.crate',
      sha256='12ipr1knzj2rwjygyllfi5mkd0ihnbi3r61gag5n2jgyk5bmyl8s',
      url='https://static.crates.io/crates/windows_x86_64_msvc/windows_x86_64_msvc-0.48.0.crate',
    ),
    origin(
      name='yansi-0.5.1.crate',
      sha256='1v4qljgzh73knr7291cgwrf56zrvhmpn837n5n5pypzq1kciq109',
      url='https://static.crates.io/crates/yansi/yansi-0.5.1.crate',
    ),
  ),
  impure_host_toolchain=True,
  synopsis='Fast semantic linter for Nix using tree-sitter',
  home_page='https://github.com/nix-community/nixpkgs-lint',
  license='MIT',
)
