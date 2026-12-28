# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cargo_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# The Cargo build sandbox has no network access and the source tree does
# not vendor its dependencies. Fetch every Cargo.lock crate from crates.io
# and assemble the offline vendor directory in the build phase.
_CRATES = (
  ('adler2', '2.0.0', '512761e0bb2578dd7380c6baaa0f4ce03e84f95e960231d1dec8bf4d7d6e2627'),
  ('anstream', '0.6.15', '64e15c1ab1f89faffbf04a634d5e1962e9074f2741eef6d97f3c4e322426d526'),
  ('anstyle', '1.0.8', '1bec1de6f59aedf83baf9ff929c98f2ad654b97c9510f4e70cf6f661d49fd5b1'),
  ('anstyle-parse', '0.2.5', 'eb47de1e80c2b463c735db5b217a0ddc39d612e7ac9e2e96a5aed1f57616c1cb'),
  ('anstyle-query', '1.1.1', '6d36fc52c7f6c869915e99412912f22093507da8d9e942ceaf66fe4b7c14422a'),
  ('anstyle-wincon', '3.0.4', '5bf74e1b6e971609db8ca7a9ce79fd5768ab6ae46441c572e46cf596f59e57f8'),
  ('base64', '0.22.1', '72b3254f16251a8381aa12e40e3c4d2f0199f8c6508fbecb9d91f575e0fbb8c6'),
  ('bitflags', '1.3.2', 'bef38d45163c2f1dde094a7dfd33ccf595c92905c8f8f4fdc18d06fb1037718a'),
  ('bitflags', '2.6.0', 'b048fb63fd8b5923fc5aa7b340d8e156aec7ec02f0c78fa8a6ddc2613f6f71de'),
  ('cc', '1.1.14', '50d2eb3cd3d1bf4529e31c215ee6f93ec5a3d536d9f578f93d9d33ee19562932'),
  ('cfg-if', '1.0.0', 'baf1de4339761588bc0619e3cbc0120ee582ebb74b53b4efbf79117bd2da40fd'),
  ('cfg_aliases', '0.1.1', 'fd16c4719339c4530435d38e511904438d07cce7950afa3718a84ac36c10e89e'),
  ('clap', '4.5.16', 'ed6719fffa43d0d87e5fd8caeab59be1554fb028cd30edc88fc4369b17971019'),
  ('clap_builder', '4.5.15', '216aec2b177652e3846684cbfe25c9964d18ec45234f0f5da5157b207ed1aab6'),
  ('clap_complete', '4.5.23', '531d7959c5bbb6e266cecdd0f20213639c3a5c3e4d615f97db87661745f781ff'),
  ('clap_lex', '0.7.2', '1462739cb27611015575c0c11df5df7601141071f07518d56fcc1be504cbec97'),
  ('clipboard-win', '5.4.0', '15efe7a882b08f34e38556b14f2fb3daa98769d06c7f0c1b076dfd0d983bc892'),
  ('colorchoice', '1.0.2', 'd3fd119d74b830634cea2a0f58bbd0d54540518a14397557951e79340abc28c0'),
  ('crc32fast', '1.4.2', 'a97769d94ddab943e4510d138150169a2758b5ef3eb191a9ee688de3e23ef7b3'),
  ('deranged', '0.3.11', 'b42b6fa04a440b495c8b04d0e71b707c585f83cb9cb28cf8cd0d976c315e31b4'),
  ('diff', '0.1.13', '56254986775e3233ffa9c4d7d3faaf6d36a2c09d30b20687e9f88bc8bafc16c8'),
  ('directories', '5.0.1', '9a49173b84e034382284f27f1af4dcbbd231ffa358c0fe316541a7337f376a35'),
  ('dirs-sys', '0.4.1', '520f05a5cbd335fae5a99ff7a6ab8627577660ee5cfd6a94a6a929b52ff0321c'),
  ('endian-type', '0.1.2', 'c34f04666d835ff5d62e058c3995147c06f42fe86ff053337632bca83e42702d'),
  ('equivalent', '1.0.1', '5443807d6dff69373d433ab9ef5378ad8df50ca6298caf15de6e52e24aaf54d5'),
  ('errno', '0.3.9', '534c5cf6194dfab3db3242765c03bbe257cf92f22b38f6bc0c58d59108a820ba'),
  ('error-code', '3.2.0', 'a0474425d51df81997e2f90a21591180b38eccf27292d755f3e30750225c175b'),
  ('fd-lock', '4.0.2', '7e5768da2206272c81ef0b5e951a41862938a6070da63bcea197899942d3b947'),
  ('flate2', '1.0.33', '324a1be68054ef05ad64b861cc9eaf1d623d2d8cb25b4bf2cb9cdd902b4bf253'),
  ('form_urlencoded', '1.2.1', 'e13624c2627564efccf4934284bdd98cbaa14e79b0b5a141218e507b3a823456'),
  ('getrandom', '0.2.15', 'c4567c8db10ae91089c99af84c68c38da3ec2f087c3f82960bcdbf3656b6f4d7'),
  ('hashbrown', '0.14.5', 'e5274423e17b7c9fc20b6e7e208532f9b19825d82dfd615708b70edd83df41f1'),
  ('home', '0.5.9', 'e3d1354bf6b7235cb4a0576c2619fd4ed18183f689b12b006a0ee7329eeff9a5'),
  ('idna', '0.5.0', '634d9b1461af396cad843f47fdba5597a4f9e6ddd4bfb6ff5d85028c25cb12f6'),
  ('indexmap', '2.4.0', '93ead53efc7ea8ed3cfb0c79fc8023fbb782a5432b52830b6518941cebe6505c'),
  ('is_terminal_polyfill', '1.70.1', '7943c866cc5cd64cbc25b2e01621d07fa8eb2a1a23160ee81ce38704e97b8ecf'),
  ('itoa', '1.0.11', '49f1f14873335454500d59611f1cf4a4b0f786f9ac11f4312a78e4cf2566695b'),
  ('libc', '0.2.158', 'd8adc4bb1803a324070e64a98ae98f38934d91957a99cfb3a43dcbc01bc56439'),
  ('libredox', '0.0.2', '3af92c55d7d839293953fcd0fda5ecfe93297cfde6ffbdec13b41d99c0ba6607'),
  ('libredox', '0.1.3', 'c0ff37bd590ca25063e35af745c343cb7a0271906fb7b37e4813e8f79f00268d'),
  ('linux-raw-sys', '0.4.14', '78b3ae25bc7c8c38cec158d1f2757ee79e9b3740fbc7ccf0e59e4b08d793fa89'),
  ('log', '0.4.22', 'a7a70ba024b9dc04c27ea2f0c0548feb474ec5c54bba33a7f72f873a39d07b24'),
  ('memchr', '2.7.4', '78ca9ab1a0babb1e7d5695e3530886289c18cf2f87ec19a575a0abdce112e3a3'),
  ('miniz_oxide', '0.8.0', 'e2d80299ef12ff69b16a84bb182e3b9df68b5a91574d3d4fa6e41b65deec4df1'),
  ('nibble_vec', '0.1.0', '77a5d83df9f36fe23f0c3648c6bbb8b0298bb5f1939c8f2704431371f4b84d43'),
  ('nix', '0.28.0', 'ab2156c4fce2f8df6c499cc1c763e4394b7482525bf2a9701c9d79d215f519e4'),
  ('num-conv', '0.1.0', '51d515d32fb182ee37cda2ccdcb92950d6a3c2893aa280e540671c2cd0f3b1d9'),
  ('num_threads', '0.1.7', '5c7398b9c8b70908f6371f47ed36737907c87c52af34c268fed0bf0ceb92ead9'),
  ('numtoa', '0.1.0', 'b8f8bdf33df195859076e54ab11ee78a1b208382d3a26ec40d142ffc1ecc49ef'),
  ('once_cell', '1.19.0', '3fdb12b2476b595f9358c5161aa467c2438859caa136dec86c26fdd2efe17b92'),
  ('option-ext', '0.2.0', '04744f49eae99ab78e0d5c0b603ab218f515ea8cfe5a456d7629ad883a3b6e7d'),
  ('percent-encoding', '2.3.1', 'e3148f5046208a5d56bcfc03053e3ca6334e51da8dfb19b6cdc8b306fae3283e'),
  ('powerfmt', '0.2.0', '439ee305def115ba05938db6eb1644ff94165c5ab5e9420d1c1bcedbba909391'),
  ('pretty_assertions', '1.4.0', 'af7cee1a6c8a5b9208b3cb1061f10c0cb689087b3d8ce85fb9d2dd7a29b6ba66'),
  ('proc-macro2', '1.0.86', '5e719e8df665df0d1c8fbfd238015744736151d4445ec0836b8e628aae103b77'),
  ('quote', '1.0.37', 'b5b9d34b8991d19d98081b46eacdd8eb58c6f2b201139f7c5f643cc155a633af'),
  ('radix_trie', '0.2.1', 'c069c179fcdc6a2fe24d8d18305cf085fdbd4f922c041943e203685d6a1c58fd'),
  ('redox_syscall', '0.4.1', '4722d768eff46b75989dd134e5c353f0d6296e5aaa3132e776cbdb56be7731aa'),
  ('redox_termios', '0.1.3', '20145670ba436b55d91fc92d25e71160fbfbdd57831631c8d7d36377a476f1cb'),
  ('redox_users', '0.4.6', 'ba009ff324d1fc1b900bd1fdb31564febe58a8ccc8a6fdbb93b543d33b13ca43'),
  ('ring', '0.17.8', 'c17fa4cb658e3583423e915b9f3acc01cceaee1860e33d59ebae66adc3a2dc0d'),
  ('rustix', '0.38.34', '70dc5ec042f7a43c4a73241207cecc9873a06d45debb38b329f8541d85c2730f'),
  ('rustls', '0.23.12', 'c58f8c84392efc0a126acce10fa59ff7b3d2ac06ab451a33f2741989b806b044'),
  ('rustls-pki-types', '1.8.0', 'fc0a2ce646f8655401bb81e7927b812614bd5d91dbc968696be50603510fcaf0'),
  ('rustls-webpki', '0.102.6', '8e6b52d4fda176fd835fdc55a835d4a89b8499cad995885a21149d5ad62f852e'),
  ('rustyline', '14.0.0', '7803e8936da37efd9b6d4478277f4b2b9bb5cdb37a113e8d63222e58da647e63'),
  ('ryu', '1.0.18', 'f3cb5ba0dc43242ce17de99c180e96db90b235b8a9fdc9543c96d2209116bd9f'),
  ('serde', '1.0.209', '99fce0ffe7310761ca6bf9faf5115afbc19688edd00171d81b1bb1b116c63e09'),
  ('serde_derive', '1.0.209', 'a5831b979fd7b5439637af1752d535ff49f4860c0f341d1baeb6faf0f4242170'),
  ('serde_json', '1.0.127', '8043c06d9f82bd7271361ed64f415fe5e12a77fdb52e573e7f06a516dea329ad'),
  ('serde_spanned', '0.6.7', 'eb5b1b31579f3811bf615c144393417496f152e12ac8b7663bf664f4a815306d'),
  ('shlex', '1.3.0', '0fda2ff0d084019ba4d7c6f371c95d8fd75ce3524c3cb8fb653a3023f6323e64'),
  ('smallvec', '1.13.2', '3c5e1a9a646d36c3599cd173a41282daf47c44583ad367b8e6837255952e5c67'),
  ('smawk', '0.3.2', 'b7c388c1b5e93756d0c740965c41e8822f866621d41acbdf6336a6a168f8840c'),
  ('spin', '0.9.8', '6980e8d7511241f8acf4aebddbb1ff938df5eebe98691418c4468d0b72a96a67'),
  ('strsim', '0.11.1', '7da8b5736845d9f2fcb837ea5d9e2628564b3b043a70948a3f0b778838c5fb4f'),
  ('subtle', '2.6.1', '13c2bddecc57b384dee18652358fb23172facb8a2c51ccc10d74c157bdea3292'),
  ('syn', '2.0.76', '578e081a14e0cefc3279b0472138c513f37b41a08d5a3cca9b6e4e8ceb6cd525'),
  ('terminal_size', '0.3.0', '21bebf2b7c9e0a515f6e0f8c51dc0f8e4696391e6f1ff30379559f8365fb0df7'),
  ('termion', '4.0.2', '1ccce68e518d1173e80876edd54760b60b792750d0cab6444a79101c6ea03848'),
  ('textwrap', '0.16.1', '23d434d3f8967a09480fb04132ebe0a3e088c173e6d0ee7897abbdf4eab0f8b9'),
  ('thiserror', '1.0.63', 'c0342370b38b6a11b6cc11d6a805569958d54cfa061a29969c3b5ce2ea405724'),
  ('thiserror-impl', '1.0.63', 'a4558b58466b9ad7ca0f102865eccc95938dca1a74a856f2b57b6629050da261'),
  ('time', '0.3.36', '5dfd88e563464686c916c7e46e623e520ddc6d79fa6641390f2e3fa86e83e885'),
  ('time-core', '0.1.2', 'ef927ca75afb808a4d64dd374f00a2adf8d0fcff8e7b184af886c3c87ec4a3f3'),
  ('time-macros', '0.2.18', '3f252a68540fde3a3877aeea552b832b40ab9a69e318efd078774a01ddee1ccf'),
  ('tinyvec', '1.8.0', '445e881f4f6d382d5f27c034e25eb92edd7c784ceab92a0937db7f2e9471b938'),
  ('tinyvec_macros', '0.1.1', '1f3ccbac311fea05f86f61904b462b55fb3df8837a366dfc601a0161d0532f20'),
  ('toml', '0.8.19', 'a1ed1f98e3fdc28d6d910e6737ae6ab1a93bf1985935a1193e68f93eeb68d24e'),
  ('toml_datetime', '0.6.8', '0dd7358ecb8fc2f8d014bf86f6f638ce72ba252a2c3a2572f2a795f1d23efb41'),
  ('toml_edit', '0.22.20', '583c44c02ad26b0c3f3066fe629275e50627026c51ac2e595cca4c230ce1ce1d'),
  ('unicode-bidi', '0.3.15', '08f95100a766bf4f8f28f90d77e0a5461bbdb219042e7679bebe79004fed8d75'),
  ('unicode-ident', '1.0.12', '3354b9ac3fae1ff6755cb6db53683adb661634f67557942dea4facebec0fee4b'),
  ('unicode-linebreak', '0.1.5', '3b09c83c3c29d37506a3e260c08c03743a6bb66a9cd432c6934ab501a190571f'),
  ('unicode-normalization', '0.1.23', 'a56d1686db2308d901306f92a263857ef59ea39678a5458e7cb17f01415101f5'),
  ('unicode-segmentation', '1.11.0', 'd4c87d22b6e3f4a18d4d40ef354e97c90fcb14dd91d7dc0aa9d8a1172ebf7202'),
  ('unicode-width', '0.1.13', '0336d538f7abc86d282a4189614dfaa90810dfc2c6f6427eaf88e16311dd225d'),
  ('untrusted', '0.9.0', '8ecb6da28b8a351d773b68d5825ac39017e680750f980f3a1a85cd8dd28a47c1'),
  ('ureq', '2.10.1', 'b74fc6b57825be3373f7054754755f03ac3a8f5d70015ccad699ba2029956f4a'),
  ('url', '2.5.2', '22784dbdf76fdde8af1aeda5622b546b422b6fc585325248a2bf9f5e41e94d6c'),
  ('utf8parse', '0.2.2', '06abde3611657adf66d383f00b093d7faecc7fa57071cce2578660c9f1010821'),
  ('wasi', '0.11.0+wasi-snapshot-preview1', '9c8d87e72b64a3b4db28d11ce29237c246188f4f51057d65a7eab63b7987e423'),
  ('webpki-roots', '0.26.3', 'bd7c23921eeb1713a4e851530e9b9756e4fb0e89978582942612524cf09f01cd'),
  ('windows-sys', '0.48.0', '677d2418bec65e3338edb076e806bc1ec15693c5d0104683f2efe857f61056a9'),
  ('windows-sys', '0.52.0', '282be5f36a8ce781fad8c8ae18fa3f9beff57ec1b52cb3de0789201425d9a33d'),
  ('windows-targets', '0.48.5', '9a2fa6e2155d7247be68c096456083145c183cbbbc2764150dda45a87197940c'),
  ('windows-targets', '0.52.6', '9b724f72796e036ab90c1021d4780d4d3d648aca59e491e6b98e725b84e99973'),
  ('windows_aarch64_gnullvm', '0.48.5', '2b38e32f0abccf9987a4e3079dfb67dcd799fb61361e53e2882c3cbaf0d905d8'),
  ('windows_aarch64_gnullvm', '0.52.6', '32a4622180e7a0ec044bb555404c800bc9fd9ec262ec147edd5989ccd0c02cd3'),
  ('windows_aarch64_msvc', '0.48.5', 'dc35310971f3b2dbbf3f0690a219f40e2d9afcf64f9ab7cc1be722937c26b4bc'),
  ('windows_aarch64_msvc', '0.52.6', '09ec2a7bb152e2252b53fa7803150007879548bc709c039df7627cabbd05d469'),
  ('windows_i686_gnu', '0.48.5', 'a75915e7def60c94dcef72200b9a8e58e5091744960da64ec734a6c6e9b3743e'),
  ('windows_i686_gnu', '0.52.6', '8e9b5ad5ab802e97eb8e295ac6720e509ee4c243f69d781394014ebfe8bbfa0b'),
  ('windows_i686_gnullvm', '0.52.6', '0eee52d38c090b3caa76c563b86c3a4bd71ef1a819287c19d586d7334ae8ed66'),
  ('windows_i686_msvc', '0.48.5', '8f55c233f70c4b27f66c523580f78f1004e8b5a8b659e05a4eb49d4166cca406'),
  ('windows_i686_msvc', '0.52.6', '240948bc05c5e7c6dabba28bf89d89ffce3e303022809e73deaefe4f6ec56c66'),
  ('windows_x86_64_gnu', '0.48.5', '53d40abd2583d23e4718fddf1ebec84dbff8381c07cae67ff7768bbf19c6718e'),
  ('windows_x86_64_gnu', '0.52.6', '147a5c80aabfbf0c7d901cb5895d1de30ef2907eb21fbbab29ca94c5b08b1a78'),
  ('windows_x86_64_gnullvm', '0.48.5', '0b7b52767868a23d5bab768e390dc5f5c55825b6d30b86c844ff2dc7414044cc'),
  ('windows_x86_64_gnullvm', '0.52.6', '24d5b23dc417412679681396f2b49f3de8c1473deb516bd34410872eff51ed0d'),
  ('windows_x86_64_msvc', '0.48.5', 'ed94fce61571a4006852b7389a063ab983c02eb1bb37b47f8272ce92d06d9538'),
  ('windows_x86_64_msvc', '0.52.6', '589f6da84c646204747d1270a2a5661ea66ed1cced2631d546fdfb155959f9ec'),
  ('winnow', '0.6.18', '68a9bda4691f099d435ad181000724da8e5899daa10713c2d432552b9ccd3a6f'),
  ('yansi', '0.5.1', '09041cd90cf85f7f8b2df60c646f853b7f535ce68f85244eb6731cf89fa498ec'),
  ('zeroize', '1.8.1', 'ced3678a2879b30306d323f4542626697a464a97c0a07c9aebf7ebca65cd4dde'),
)

_CRATE_SOURCES = tuple(
  origin(
    name=f'{name}-{version}.crate',
    sha256=checksum,
    url=f'https://static.crates.io/crates/{name}/{name}-{version}.crate',
  )
  for name, version, checksum in _CRATES
)

_BUILD = Shell(
  Text(
    r'''set -eu
mkdir -p vendor .cargo
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  tar xf "$path" -C vendor
  dir=${name%.crate}
  chmod -R u+w "vendor/$dir"
  checksum=$(sha256sum "$path")
  checksum=${checksum%% *}
  printf '{"files":{},"package":"%s"}\n' "$checksum" \
    > "vendor/$dir/.cargo-checksum.json"
done
cat > .cargo/config.toml <<'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF
cargo build --release --offline --locked --bin peertube-viewer-rs'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/bin"
install -m755 target/release/peertube-viewer-rs \
  "$out/bin/peertube-viewer-rs"
if [ -f peertube-viewer-rs.1 ]; then
  install -Dm444 peertube-viewer-rs.1 \
    "$out/share/man/man1/peertube-viewer-rs.1"
fi'''
  )
)

nix_peertube_viewer = package(
  name='peertube-viewer',
  version='1.8.6',
  source=origin(
    name='source',
    sha256='18sxqc55x0j73ws2hp4l41hhnjd39pdrvihy54mhb2k69n9rcdv7',
    url='https://gitlab.com/api/v4/projects/peertube-viewer%2Fpeertube-viewer-rs/repository/archive.tar.gz?sha=v1.8.6',
    recursive=True,
    directory=True,
  ),
  sources=_CRATE_SOURCES,
  build_system=cargo_build_system,
  phases=cargo_build_system.phases.replace('build', (_BUILD,)).replace('install', (_INSTALL,)),
  impure_host_toolchain=True,
  synopsis='Simple CLI browser for the peertube federated video platform',
  home_page='https://gitlab.com/peertube-viewer/peertube-viewer-rs',
  license='AGPL-3.0-only',
)
