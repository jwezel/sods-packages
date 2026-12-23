# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cargo_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell

# The crates.io crate archive carries no vendored dependencies and the build
# sandbox has no network access.  Fetch every locked crate as an extra source
# and assemble Cargo's vendor directory before building offline.
_BUILD = Shell(
  Text(
    r'''set -eu
mkdir -p vendor .cargo
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  case "$name" in
    approx-0.5.1.crate) dir='approx-0.5.1'; checksum='cab112f0a86d568ea0e627cc1d6be74a1e9cd55214684db5561995f6dad897c6' ;;
    argh-0.1.8.crate) dir='argh-0.1.8'; checksum='a7e7e4aa7e40747e023c0761dafcb42333a9517575bbf1241747f68dd3177a62' ;;
    argh_derive-0.1.8.crate) dir='argh_derive-0.1.8'; checksum='69f2bd7ff6ed6414f4e5521bd509bae46454bbd513801767ced3f21a751ab4bc' ;;
    argh_shared-0.1.8.crate) dir='argh_shared-0.1.8'; checksum='47253b98986dafc7a3e1cf3259194f1f47ac61abb57a57f46ec09e48d004ecda' ;;
    autocfg-1.1.0.crate) dir='autocfg-1.1.0'; checksum='d468802bab17cbc0cc575e9b053f41e72aa36bfa6b7f55e3529ffa43161b97fa' ;;
    cfg-if-1.0.0.crate) dir='cfg-if-1.0.0'; checksum='baf1de4339761588bc0619e3cbc0120ee582ebb74b53b4efbf79117bd2da40fd' ;;
    colorous-1.0.6.crate) dir='colorous-1.0.6'; checksum='98804822ee752112e060b40110ae0188eff72b036baf49e61a9f2028eaf33164' ;;
    find-crate-0.6.3.crate) dir='find-crate-0.6.3'; checksum='59a98bbaacea1c0eb6a0876280051b892eb73594fd90cf3b20e9c817029c57d2' ;;
    getrandom-0.2.7.crate) dir='getrandom-0.2.7'; checksum='4eb1a864a501629691edf6c15a593b7a51eebaa1e8468e9ddc623de7c9b58ec6' ;;
    heck-0.3.3.crate) dir='heck-0.3.3'; checksum='6d621efb26863f0e9924c6ac577e8275e5e6b77455db64ffa6c65c904e9e132c' ;;
    libc-0.2.126.crate) dir='libc-0.2.126'; checksum='349d5a591cd28b49e1d1037471617a32ddcda5731b99419008085f72d5a53836' ;;
    num-traits-0.2.15.crate) dir='num-traits-0.2.15'; checksum='578ede34cf02f8924ab9447f50c28075b4d3e5b269972345e7e0372b38c6cdcd' ;;
    palette-0.6.0.crate) dir='palette-0.6.0'; checksum='f9735f7e1e51a3f740bacd5dc2724b61a7806f23597a8736e679f38ee3435d18' ;;
    palette_derive-0.6.0.crate) dir='palette_derive-0.6.0'; checksum='7799c3053ea8a6d8a1193c7ba42f534e7863cf52e378a7f90406f4a645d33bad' ;;
    phf-0.9.0.crate) dir='phf-0.9.0'; checksum='b2ac8b67553a7ca9457ce0e526948cad581819238f4a9d1ea74545851fa24f37' ;;
    phf_generator-0.9.1.crate) dir='phf_generator-0.9.1'; checksum='d43f3220d96e0080cc9ea234978ccd80d904eafb17be31bb0f76daaea6493082' ;;
    phf_macros-0.9.0.crate) dir='phf_macros-0.9.0'; checksum='b706f5936eb50ed880ae3009395b43ed19db5bff2ebd459c95e7bf013a89ab86' ;;
    phf_shared-0.9.0.crate) dir='phf_shared-0.9.0'; checksum='a68318426de33640f02be62b4ae8eb1261be2efbc337b60c54d845bf4484e0d9' ;;
    ppv-lite86-0.2.16.crate) dir='ppv-lite86-0.2.16'; checksum='eb9f9e6e233e5c4a35559a617bf40a4ec447db2e84c20b55a6f83167b7e57872' ;;
    proc-macro-hack-0.5.19.crate) dir='proc-macro-hack-0.5.19'; checksum='dbf0c48bc1d91375ae5c3cd81e3722dff1abcf81a30960240640d223f59fe0e5' ;;
    proc-macro2-1.0.40.crate) dir='proc-macro2-1.0.40'; checksum='dd96a1e8ed2596c337f8eae5f24924ec83f5ad5ab21ea8e455d3566c69fbcaf7' ;;
    quote-1.0.20.crate) dir='quote-1.0.20'; checksum='3bcdf212e9776fbcb2d23ab029360416bb1706b1aea2d1a5ba002727cbcab804' ;;
    rand-0.8.5.crate) dir='rand-0.8.5'; checksum='34af8d1a0e25924bc5b7c43c079c942339d8f0a8b57c39049bef581b46327404' ;;
    rand_chacha-0.3.1.crate) dir='rand_chacha-0.3.1'; checksum='e6c10a63a0fa32252be49d21e7709d4d4baf8d231c2dbce1eaa8141b9b127d88' ;;
    rand_core-0.6.3.crate) dir='rand_core-0.6.3'; checksum='d34f1408f55294453790c48b2f1ebbb1c5b4b7563eb1f418bcfcfdbb06ebb4e7' ;;
    serde-1.0.139.crate) dir='serde-1.0.139'; checksum='0171ebb889e45aa68b44aee0859b3eede84c6f5f5c228e6f140c0b2a0a46cad6' ;;
    siphasher-0.3.10.crate) dir='siphasher-0.3.10'; checksum='7bd3e3206899af3f8b12af284fafc038cc1dc2b41d1b89dd17297221c5d225de' ;;
    syn-1.0.98.crate) dir='syn-1.0.98'; checksum='c50aef8a904de4c23c788f104b7dddc7d6f79c647c7c8ce4cc8f73eb0ca773dd' ;;
    toml-0.5.9.crate) dir='toml-0.5.9'; checksum='8d82e1a7758622a465f8cee077614c73484dac5b836c02ff6a40d5d1010324d7' ;;
    unicode-ident-1.0.1.crate) dir='unicode-ident-1.0.1'; checksum='5bd2fe26506023ed7b5e1e315add59d6f584c621d037f9368fea9cfb988f368c' ;;
    unicode-segmentation-1.9.0.crate) dir='unicode-segmentation-1.9.0'; checksum='7e8820f5d777f6224dc4be3632222971ac30164d4a258d595640799554ebfd99' ;;
    wasi-0.11.0+wasi-snapshot-preview1.crate) dir='wasi-0.11.0+wasi-snapshot-preview1'; checksum='9c8d87e72b64a3b4db28d11ce29237c246188f4f51057d65a7eab63b7987e423' ;;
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

nix_pkg_0x = package(
  name='0x',
  version='0.1.0',
  source=origin(
    name='ohx-0.1.0.tar.gz',
    sha256='17pg7yc9955jzjf22191rhi02gg9j3bralnq0sfd0x8qqk84avwa',
    url='https://static.crates.io/crates/ohx/0.1.0/download',
    recursive=True,
    directory=True,
  ),
  build_system=cargo_build_system,
  phases=cargo_build_system.phases.replace('build', (_BUILD,)),
  sources=(
    origin(
      name='approx-0.5.1.crate',
      sha256='1ilpv3dgd58rasslss0labarq7jawxmivk17wsh8wmkdm3q15cfa',
      url='https://static.crates.io/crates/approx/approx-0.5.1.crate',
    ),
    origin(
      name='argh-0.1.8.crate',
      sha256='0qks2z9qvxj72wjg3fvmfm8sjcr3nkydlq877h17wx20gsmf9rx7',
      url='https://static.crates.io/crates/argh/argh-0.1.8.crate',
    ),
    origin(
      name='argh_derive-0.1.8.crate',
      sha256='1g5l39simwnkrrkig00ksnxm8r74p84xa6sjwps18r7dyrzvvwk9',
      url='https://static.crates.io/crates/argh_derive/argh_derive-0.1.8.crate',
    ),
    origin(
      name='argh_shared-0.1.8.crate',
      sha256='1npc0k84i7n0dvs5fymmmdhsqiqz9wcmjcngw6iwgbvdk2c3n9a7',
      url='https://static.crates.io/crates/argh_shared/argh_shared-0.1.8.crate',
    ),
    origin(
      name='autocfg-1.1.0.crate',
      sha256='1ylp3cb47ylzabimazvbz9ms6ap784zhb6syaz6c1jqpmcmq0s6l',
      url='https://static.crates.io/crates/autocfg/autocfg-1.1.0.crate',
    ),
    origin(
      name='cfg-if-1.0.0.crate',
      sha256='1za0vb97n4brpzpv8lsbnzmq5r8f2b0cpqqr0sy8h5bn751xxwds',
      url='https://static.crates.io/crates/cfg-if/cfg-if-1.0.0.crate',
    ),
    origin(
      name='colorous-1.0.6.crate',
      sha256='0r1iygm2h84z3bk4kbvb0cmzgvw806p100dlc3h148bmxqi4i04q',
      url='https://static.crates.io/crates/colorous/colorous-1.0.6.crate',
    ),
    origin(
      name='find-crate-0.6.3.crate',
      sha256='1ljpkh11gj7940xwz47xjhsvfbl93c2q0ql7l2v0w77amjx8paar',
      url='https://static.crates.io/crates/find-crate/find-crate-0.6.3.crate',
    ),
    origin(
      name='getrandom-0.2.7.crate',
      sha256='1ilfnp4yfgb2vjfqwip8l6xfwlbs7dcmmhgnxn8rcqh1lmjaicaf',
      url='https://static.crates.io/crates/getrandom/getrandom-0.2.7.crate',
    ),
    origin(
      name='heck-0.3.3.crate',
      sha256='0b0kkr790p66lvzn9nsmfjvydrbmh9z5gb664jchwgw64vxiwqkd',
      url='https://static.crates.io/crates/heck/heck-0.3.3.crate',
    ),
    origin(
      name='libc-0.2.126.crate',
      sha256='0diqlpap4pq81284368vffjwvp9jg9hp2x03s7hlk2yj3icmm79l',
      url='https://static.crates.io/crates/libc/libc-0.2.126.crate',
    ),
    origin(
      name='num-traits-0.2.15.crate',
      sha256='1kfdqqw2ndz0wx2j75v9nbjx7d3mh3150zs4p5595y02rwsdx3jp',
      url='https://static.crates.io/crates/num-traits/num-traits-0.2.15.crate',
    ),
    origin(
      name='palette-0.6.0.crate',
      sha256='062x8giqxwvrwqv8fyjr4dpq19v19drc4pfdp90gg8si3rz5ywzr',
      url='https://static.crates.io/crates/palette/palette-0.6.0.crate',
    ),
    origin(
      name='palette_derive-0.6.0.crate',
      sha256='1b9vsd2sdx060kwsfy73ab7n6y2facps8yrw36hxi9m87q2w76bp',
      url='https://static.crates.io/crates/palette_derive/palette_derive-0.6.0.crate',
    ),
    origin(
      name='phf-0.9.0.crate',
      sha256='0dsgl8gqaia5lwg9sjlg4ccihn5dija2drg0gi2sjz1samkqpb5j',
      url='https://static.crates.io/crates/phf/phf-0.9.0.crate',
    ),
    origin(
      name='phf_generator-0.9.1.crate',
      sha256='10ih96kaxnkn1yxk3ghpzgm09nc0rn69fd52kv68003fv4h34gyl',
      url='https://static.crates.io/crates/phf_generator/phf_generator-0.9.1.crate',
    ),
    origin(
      name='phf_macros-0.9.0.crate',
      sha256='11mbi4x03gz7jnf4bg9fzxdxn6gd8ddkj29hms0dh3mmds9za1mp',
      url='https://static.crates.io/crates/phf_macros/phf_macros-0.9.0.crate',
    ),
    origin(
      name='phf_shared-0.9.0.crate',
      sha256='1ng0hi2byifqah6bcdy3zcpbwq8jxgl4laz65gq40dp3dm11i0x6',
      url='https://static.crates.io/crates/phf_shared/phf_shared-0.9.0.crate',
    ),
    origin(
      name='ppv-lite86-0.2.16.crate',
      sha256='0wkqwnvnfcgqlrahphl45vdlgi2f1bs7nqcsalsllp1y4dp9x7zb',
      url='https://static.crates.io/crates/ppv-lite86/ppv-lite86-0.2.16.crate',
    ),
    origin(
      name='proc-macro-hack-0.5.19.crate',
      sha256='1rg0kzsj7lj00qj602d3h77spwfz48vixn1wbjp7a4yrq65w9w6v',
      url='https://static.crates.io/crates/proc-macro-hack/proc-macro-hack-0.5.19.crate',
    ),
    origin(
      name='proc-macro2-1.0.40.crate',
      sha256='1xyazdlnqmnkapjah7mjbanzb0zc4i4z5rgaz0vw75i5xpla35nx',
      url='https://static.crates.io/crates/proc-macro2/proc-macro2-1.0.40.crate',
    ),
    origin(
      name='quote-1.0.20.crate',
      sha256='015qrb5jf9q0pajx38mfn431gfqn0hv2kc1ssarbqvvpx49g5k9v',
      url='https://static.crates.io/crates/quote/quote-1.0.20.crate',
    ),
    origin(
      name='rand-0.8.5.crate',
      sha256='013l6931nn7gkc23jz5mm3qdhf93jjf0fg64nz2lp4i51qd8vbrl',
      url='https://static.crates.io/crates/rand/rand-0.8.5.crate',
    ),
    origin(
      name='rand_chacha-0.3.1.crate',
      sha256='123x2adin558xbhvqb8w4f6syjsdkmqff8cxwhmjacpsl1ihmhg6',
      url='https://static.crates.io/crates/rand_chacha/rand_chacha-0.3.1.crate',
    ),
    origin(
      name='rand_core-0.6.3.crate',
      sha256='1rxlxc3bpzgwphcg9c9yasvv9idipcg2z2y4j0vlb52jyl418kyk',
      url='https://static.crates.io/crates/rand_core/rand_core-0.6.3.crate',
    ),
    origin(
      name='serde-1.0.139.crate',
      sha256='1mna8q52l2qc2ipqw8jwbxplrs7d7sdqbq5f8j5scnp4i6wfnw81',
      url='https://static.crates.io/crates/serde/serde-1.0.139.crate',
    ),
    origin(
      name='siphasher-0.3.10.crate',
      sha256='1pi5sb2j2wi92zfqj6qxnk11vk1qq2plya5g2a5kzbwrd0hf7lvv',
      url='https://static.crates.io/crates/siphasher/siphasher-0.3.10.crate',
    ),
    origin(
      name='syn-1.0.98.crate',
      sha256='1pbklw6fnwwgrkj8qz3wcjfggmn7vmyln44gg0yc5r2dj25fy2n5',
      url='https://static.crates.io/crates/syn/syn-1.0.98.crate',
    ),
    origin(
      name='toml-0.5.9.crate',
      sha256='1mr40c0x3ma0dbzh4v43bfn4sj3k9ihpgq6fz1js88l6fnky30ld',
      url='https://static.crates.io/crates/toml/toml-0.5.9.crate',
    ),
    origin(
      name='unicode-ident-1.0.1.crate',
      sha256='131niycgp77aiwvgjdyh47389xfnb7fmlc8ybrxys8v0a0kgxljv',
      url='https://static.crates.io/crates/unicode-ident/unicode-ident-1.0.1.crate',
    ),
    origin(
      name='unicode-segmentation-1.9.0.crate',
      sha256='16gxxda9aya0arcqs9aa9lb31b3i54i34dmyqi6j5xkpszsj123y',
      url='https://static.crates.io/crates/unicode-segmentation/unicode-segmentation-1.9.0.crate',
    ),
    origin(
      name='wasi-0.11.0+wasi-snapshot-preview1.crate',
      sha256='08z4hxwkpdpalxjps1ai9y7ihin26y9f476i53dv98v45gkqg3cw',
      url='https://static.crates.io/crates/wasi/wasi-0.11.0+wasi-snapshot-preview1.crate',
    ),
  ),
  impure_host_toolchain=True,
  synopsis='Colorful, configurable xxd',
  home_page='https://github.com/mcy/0x',
  license='Apache-2.0',
)
