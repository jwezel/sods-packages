# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import cargo_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Shell
from sods_packages.imported.nix_cargo import nix_cargo
from sods_packages.imported.nix_nasm import nix_nasm
from sods_packages.imported.nix_rustc_bootstrap import nix_rustc_bootstrap

# Nixpkgs wraps the Rust crate in buildFHSEnv for graphics libraries that the
# launcher dlopens at runtime.  The buildFHSEnv recipe has no source of its own,
# so build the unwrapped crate from the same crates.io release instead.  The
# crate archive carries no vendored dependencies and the build sandbox has no
# network access: fetch every locked crate as an extra source and assemble
# Cargo's vendor directory before building offline.
_BUILD = Shell(
  Text(
    r'''set -eu
mkdir -p vendor .cargo "$PWD/.cargo-home"
export CARGO_HOME="$PWD/.cargo-home"
printf '%s\n' "$SODS_SOURCES" | while IFS='=' read -r name path; do
  case "$name" in
    aes-0.8.4.crate) dir='aes-0.8.4'; checksum='b169f7a6d4742236a0a00c541b845991d0ac43e546831af1249753ab4c3aa3a0' ;;
    anstyle-1.0.14.crate) dir='anstyle-1.0.14'; checksum='940b3a0ca603d1eade50a4846a2afffd5ef57a9feac2c0e2ec2e14f9ead76000' ;;
    async-broadcast-0.7.2.crate) dir='async-broadcast-0.7.2'; checksum='435a87a52755b8f27fcf321ac4f04b2802e337c8c4872923137471ec39c37532' ;;
    async-recursion-1.1.1.crate) dir='async-recursion-1.1.1'; checksum='3b43422f69d8ff38f95f1b2bb76517c91589a924d1559a0e935d7c8ce0274c11' ;;
    async-trait-0.1.89.crate) dir='async-trait-0.1.89'; checksum='9035ad2d096bed7955a320ee7e2230574d28fd3c3a0f186cbea1ff3c7eed5dbb' ;;
    atomic-waker-1.1.2.crate) dir='atomic-waker-1.1.2'; checksum='1505bd5d3d116872e7271a6d4e16d81d0c8570876c8de68093a09ac269d8aac0' ;;
    autocfg-1.5.1.crate) dir='autocfg-1.5.1'; checksum='f2032f911046de80f0a198e0901378627c33f59ea0ac00e363d481118bd70a53' ;;
    aws-lc-rs-1.17.1.crate) dir='aws-lc-rs-1.17.1'; checksum='4342d8937fc7e5dd9b1c60292261c0670c882a2cd1719cfc11b1af41731e32ad' ;;
    aws-lc-sys-0.42.0.crate) dir='aws-lc-sys-0.42.0'; checksum='6d9ceb1da931507a12f4fccea479dccd00da1943e1b4ae72d8e502d707361444' ;;
    base64-0.22.1.crate) dir='base64-0.22.1'; checksum='72b3254f16251a8381aa12e40e3c4d2f0199f8c6508fbecb9d91f575e0fbb8c6' ;;
    bitflags-2.13.0.crate) dir='bitflags-2.13.0'; checksum='b4388bee8683e3d04af747c73422af53102d2bd24d9eadb6cbc100baef4b43f8' ;;
    block-buffer-0.10.4.crate) dir='block-buffer-0.10.4'; checksum='3078c7629b62d3f0439517fa394996acacc5cbc91c5a20d8c658e77abd503a71' ;;
    block-buffer-0.12.1.crate) dir='block-buffer-0.12.1'; checksum='d2f6c7dbe95a6ed67ad9f18e57daf93a2f034c524b99fd2b76d18fdfeb6660aa' ;;
    block-padding-0.3.3.crate) dir='block-padding-0.3.3'; checksum='a8894febbff9f758034a5b8e12d87918f56dfc64a8e1fe757d65e29041538d93' ;;
    bumpalo-3.20.3.crate) dir='bumpalo-3.20.3'; checksum='72f5acc6cb2ba439de613abc23857ec3d78374d8ed5ac84e9d11336e87da8649' ;;
    bytes-1.12.1.crate) dir='bytes-1.12.1'; checksum='fc652a48c352aef3ea3aed32080501cf3ef6ed5da78602a020c991775b0aff04' ;;
    bzip2-0.6.1.crate) dir='bzip2-0.6.1'; checksum='f3a53fac24f34a81bc9954b5d6cfce0c21e18ec6959f44f56e8e90e4bb7c346c' ;;
    cbc-0.1.2.crate) dir='cbc-0.1.2'; checksum='26b52a9543ae338f279b96b0b9fed9c8093744685043739079ce85cd58f289a6' ;;
    cc-1.2.67.crate) dir='cc-1.2.67'; checksum='e17dd265a7d0f31ef544e1b20e03add05d3b45b491b633b10d67145d2acc1a38' ;;
    cfg-if-1.0.4.crate) dir='cfg-if-1.0.4'; checksum='9330f8b2ff13f34540b44e946ef35111825727b38d33286ef986142615121801' ;;
    cfg_aliases-0.2.1.crate) dir='cfg_aliases-0.2.1'; checksum='613afe47fcd5fac7ccf1db93babcb082c5994d996f20b8b159f2ad1658eb5724' ;;
    chacha20-0.10.1.crate) dir='chacha20-0.10.1'; checksum='d524456ba66e72eb8b115ff89e01e497f8e6d11d78b70b1aa13c0fbd97540a81' ;;
    cipher-0.4.4.crate) dir='cipher-0.4.4'; checksum='773f3b9af64447d2ce9850330c473515014aa235e6a783b02db81ff39e4a3dad' ;;
    clap-4.6.1.crate) dir='clap-4.6.1'; checksum='1ddb117e43bbf7dacf0a4190fef4d345b9bad68dfc649cb349e7d17d28428e51' ;;
    clap_builder-4.6.0.crate) dir='clap_builder-4.6.0'; checksum='714a53001bf66416adb0e2ef5ac857140e7dc3a0c48fb28b2f10762fc4b5069f' ;;
    clap_lex-1.1.0.crate) dir='clap_lex-1.1.0'; checksum='c8d4a3bb8b1e0c1050499d1815f5ab16d04f0959b233085fb31653fbfc9d98f9' ;;
    cmake-0.1.58.crate) dir='cmake-0.1.58'; checksum='c0f78a02292a74a88ac736019ab962ece0bc380e3f977bf72e376c5d78ff0678' ;;
    combine-4.6.7.crate) dir='combine-4.6.7'; checksum='ba5a308b75df32fe02788e748662718f03fde005016435c444eea572398219fd' ;;
    concurrent-queue-2.5.0.crate) dir='concurrent-queue-2.5.0'; checksum='4ca0197aee26d1ae37445ee532fefce43251d24cc7c166799f4d46817f1d3973' ;;
    const-oid-0.10.2.crate) dir='const-oid-0.10.2'; checksum='a6ef517f0926dd24a1582492c791b6a4818a4d94e789a334894aa15b0d12f55c' ;;
    core-foundation-0.10.1.crate) dir='core-foundation-0.10.1'; checksum='b2a6cd9ae233e7f62ba4e9353e81a88df7fc8a5987b8d445b4d90c879bd156f6' ;;
    core-foundation-sys-0.8.7.crate) dir='core-foundation-sys-0.8.7'; checksum='773648b94d0e5d620f64f280777445740e61fe701025087ec8b57f45c791888b' ;;
    cpufeatures-0.2.17.crate) dir='cpufeatures-0.2.17'; checksum='59ed5838eebb26a2bb2e58f6d5b5316989ae9d08bab10e0e6d103e656d1b0280' ;;
    cpufeatures-0.3.0.crate) dir='cpufeatures-0.3.0'; checksum='8b2a41393f66f16b0823bb79094d54ac5fbd34ab292ddafb9a0456ac9f87d201' ;;
    crossbeam-utils-0.8.22.crate) dir='crossbeam-utils-0.8.22'; checksum='61803da095bee82a81bb1a452ecc25d3b2f1416d1897eb86430c6159ef717c17' ;;
    crypto-common-0.1.7.crate) dir='crypto-common-0.1.7'; checksum='78c8292055d1c1df0cce5d180393dc8cce0abec0a7102adb6c7b1eef6016d60a' ;;
    crypto-common-0.2.2.crate) dir='crypto-common-0.2.2'; checksum='ce6e4c961d6cd6c9a86db418387425e8bdeaf05b3c8bc1411e6dca4c252f1453' ;;
    digest-0.10.7.crate) dir='digest-0.10.7'; checksum='9ed9a281f7bc9b7576e61468ba615a66a5c8cfdff42420a70aa82701a3b1e292' ;;
    digest-0.11.3.crate) dir='digest-0.11.3'; checksum='f1dd6dbb5841937940781866fa1281a1ff7bd3bf827091440879f9994983d5c2' ;;
    displaydoc-0.2.6.crate) dir='displaydoc-0.2.6'; checksum='1ac70aa55017e108007fbaf5aa0f54b021c98f92ff8af59d42eda9da96e3dd4f' ;;
    dunce-1.0.5.crate) dir='dunce-1.0.5'; checksum='92773504d58c093f6de2459af4af33faa518c13451eb8f2b5698ed3d36e7c813' ;;
    endi-1.1.1.crate) dir='endi-1.1.1'; checksum='66b7e2430c6dff6a955451e2cfc438f09cea1965a9d6f87f7e3b90decc014099' ;;
    enumflags2-0.7.12.crate) dir='enumflags2-0.7.12'; checksum='1027f7680c853e056ebcec683615fb6fbbc07dbaa13b4d5d9442b146ded4ecef' ;;
    enumflags2_derive-0.7.12.crate) dir='enumflags2_derive-0.7.12'; checksum='67c78a4d8fdf9953a5c9d458f9efe940fd97a0cab0941c075a813ac594733827' ;;
    equivalent-1.0.2.crate) dir='equivalent-1.0.2'; checksum='877a4ace8713b0bcf2a4e7eec82529c029f1d0619886d18145fea96c3ffe5c0f' ;;
    errno-0.3.14.crate) dir='errno-0.3.14'; checksum='39cab71617ae0d63f51a36d69f866391735b51691dbda63cf6f96d042b63efeb' ;;
    event-listener-5.4.1.crate) dir='event-listener-5.4.1'; checksum='e13b66accf52311f30a0db42147dadea9850cb48cd070028831ae5f5d4b856ab' ;;
    event-listener-strategy-0.5.4.crate) dir='event-listener-strategy-0.5.4'; checksum='8be9f3dfaaffdae2972880079a491a1a8bb7cbed0b8dd7a347f668b4150a3b93' ;;
    fastrand-2.4.1.crate) dir='fastrand-2.4.1'; checksum='9f1f227452a390804cdb637b74a86990f2a7d7ba4b7d5693aac9b4dd6defd8d6' ;;
    find-msvc-tools-0.1.9.crate) dir='find-msvc-tools-0.1.9'; checksum='5baebc0774151f905a1a2cc41989300b1e6fbb29aff0ceffa1064fdd3088d582' ;;
    form_urlencoded-1.2.2.crate) dir='form_urlencoded-1.2.2'; checksum='cb4cb245038516f5f85277875cdaa4f7d2c9a0fa0468de06ed190163b1581fcf' ;;
    fs_extra-1.3.0.crate) dir='fs_extra-1.3.0'; checksum='42703706b716c37f96a77aea830392ad231f44c9e9a67872fa5548707e11b11c' ;;
    futures-channel-0.3.32.crate) dir='futures-channel-0.3.32'; checksum='07bbe89c50d7a535e539b8c17bc0b49bdb77747034daa8087407d655f3f7cc1d' ;;
    futures-core-0.3.32.crate) dir='futures-core-0.3.32'; checksum='7e3450815272ef58cec6d564423f6e755e25379b217b0bc688e295ba24df6b1d' ;;
    futures-io-0.3.32.crate) dir='futures-io-0.3.32'; checksum='cecba35d7ad927e23624b22ad55235f2239cfa44fd10428eecbeba6d6a717718' ;;
    futures-lite-2.6.1.crate) dir='futures-lite-2.6.1'; checksum='f78e10609fe0e0b3f4157ffab1876319b5b0db102a2c60dc4626306dc46b44ad' ;;
    futures-macro-0.3.32.crate) dir='futures-macro-0.3.32'; checksum='e835b70203e41293343137df5c0664546da5745f82ec9b84d40be8336958447b' ;;
    futures-sink-0.3.32.crate) dir='futures-sink-0.3.32'; checksum='c39754e157331b013978ec91992bde1ac089843443c49cbc7f46150b0fad0893' ;;
    futures-task-0.3.32.crate) dir='futures-task-0.3.32'; checksum='037711b3d59c33004d3856fbdc83b99d4ff37a24768fa1be9ce3538a1cde4393' ;;
    futures-util-0.3.32.crate) dir='futures-util-0.3.32'; checksum='389ca41296e6190b48053de0321d02a77f32f8a5d2461dd38762c0593805c6d6' ;;
    generic-array-0.14.7.crate) dir='generic-array-0.14.7'; checksum='85649ca51fd72272d7821adaf274ad91c288277713d9c18820d8499a7ff69e9a' ;;
    getrandom-0.2.17.crate) dir='getrandom-0.2.17'; checksum='ff2abc00be7fca6ebc474524697ae276ad847ad0a6b3faa4bcb027e9a4614ad0' ;;
    getrandom-0.4.3.crate) dir='getrandom-0.4.3'; checksum='300e883d756b2e4ec94e02791f39b04b522276138852cfc41d9fb7e904106099' ;;
    hashbrown-0.17.1.crate) dir='hashbrown-0.17.1'; checksum='ed5909b6e89a2db4456e54cd5f673791d7eca6732202bbf2a9cc504fe2f9b84a' ;;
    hex-0.4.3.crate) dir='hex-0.4.3'; checksum='7f24254aa9a54b5c858eaee2f5bccdb46aaf0e486a595ed5fd8f86ba55232a70' ;;
    hkdf-0.12.4.crate) dir='hkdf-0.12.4'; checksum='7b5f8eb2ad728638ea2c7d47a21db23b7b58a72ed6a38256b8a1849f15fbbdf7' ;;
    hmac-0.12.1.crate) dir='hmac-0.12.1'; checksum='6c49c37c09c17a53d937dfbb742eb3a961d65a994e6bcdcf37e7399d0cc8ab5e' ;;
    http-1.4.2.crate) dir='http-1.4.2'; checksum='6970f50e31d6fc17d3fa27329444bfa74e196cf62e95052a3f6fee181dba6425' ;;
    http-body-1.1.0.crate) dir='http-body-1.1.0'; checksum='ca2a8f2913ee65f60facd6a5905613afaa448497a0230cc41ce022d93290bc2c' ;;
    http-body-util-0.1.4.crate) dir='http-body-util-0.1.4'; checksum='e9f41fd6a08e4d4ec69df65976da761afd5ad5e58a9d4acb46bd1c953a9e3ff2' ;;
    httparse-1.10.1.crate) dir='httparse-1.10.1'; checksum='6dbf3de79e51f3d586ab4cb9d5c3e2c14aa28ed23d180cf89b4df0454a69cc87' ;;
    hybrid-array-0.4.13.crate) dir='hybrid-array-0.4.13'; checksum='818356c5132c1fede50f837ca96afbe78ff42413047f4abb886217845e1b6c8c' ;;
    hyper-1.10.1.crate) dir='hyper-1.10.1'; checksum='55281c53a1894c864990125767da440a4e630446785086f52523b20033b74498' ;;
    hyper-rustls-0.27.9.crate) dir='hyper-rustls-0.27.9'; checksum='33ca68d021ef39cf6463ab54c1d0f5daf03377b70561305bb89a8f83aab66e0f' ;;
    hyper-util-0.1.20.crate) dir='hyper-util-0.1.20'; checksum='96547c2556ec9d12fb1578c4eaf448b04993e7fb79cbaad930a656880a6bdfa0' ;;
    icu_collections-2.2.0.crate) dir='icu_collections-2.2.0'; checksum='2984d1cd16c883d7935b9e07e44071dca8d917fd52ecc02c04d5fa0b5a3f191c' ;;
    icu_locale_core-2.2.0.crate) dir='icu_locale_core-2.2.0'; checksum='92219b62b3e2b4d88ac5119f8904c10f8f61bf7e95b640d25ba3075e6cac2c29' ;;
    icu_normalizer-2.2.0.crate) dir='icu_normalizer-2.2.0'; checksum='c56e5ee99d6e3d33bd91c5d85458b6005a22140021cc324cea84dd0e72cff3b4' ;;
    icu_normalizer_data-2.2.0.crate) dir='icu_normalizer_data-2.2.0'; checksum='da3be0ae77ea334f4da67c12f149704f19f81d1adf7c51cf482943e84a2bad38' ;;
    icu_properties-2.2.0.crate) dir='icu_properties-2.2.0'; checksum='bee3b67d0ea5c2cca5003417989af8996f8604e34fb9ddf96208a033901e70de' ;;
    icu_properties_data-2.2.0.crate) dir='icu_properties_data-2.2.0'; checksum='8e2bbb201e0c04f7b4b3e14382af113e17ba4f63e2c9d2ee626b720cbce54a14' ;;
    icu_provider-2.2.0.crate) dir='icu_provider-2.2.0'; checksum='139c4cf31c8b5f33d7e199446eff9c1e02decfc2f0eec2c8d71f65befa45b421' ;;
    idna-1.1.0.crate) dir='idna-1.1.0'; checksum='3b0875f23caa03898994f6ddc501886a45c7d3d62d04d2d90788d47be1b1e4de' ;;
    idna_adapter-1.2.2.crate) dir='idna_adapter-1.2.2'; checksum='cb68373c0d6620ef8105e855e7745e18b0d00d3bdb07fb532e434244cdb9a714' ;;
    indexmap-2.14.0.crate) dir='indexmap-2.14.0'; checksum='d466e9454f08e4a911e14806c24e16fba1b4c121d1ea474396f396069cf949d9' ;;
    inout-0.1.4.crate) dir='inout-0.1.4'; checksum='879f10e63c20629ecabbb64a8010319738c66a5cd0c29b02d63d272b03751d01' ;;
    ipnet-2.12.0.crate) dir='ipnet-2.12.0'; checksum='d98f6fed1fde3f8c21bc40a1abb88dd75e67924f9cffc3ef95607bad8017f8e2' ;;
    itoa-1.0.18.crate) dir='itoa-1.0.18'; checksum='8f42a60cbdf9a97f5d2305f08a87dc4e09308d1276d28c869c684d7777685682' ;;
    jni-0.22.4.crate) dir='jni-0.22.4'; checksum='5efd9a482cf3a427f00d6b35f14332adc7902ce91efb778580e180ff90fa3498' ;;
    jni-macros-0.22.4.crate) dir='jni-macros-0.22.4'; checksum='a00109accc170f0bdb141fed3e393c565b6f5e072365c3bd58f5b062591560a3' ;;
    jni-sys-0.4.1.crate) dir='jni-sys-0.4.1'; checksum='c6377a88cb3910bee9b0fa88d4f42e1d2da8e79915598f65fb0c7ee14c878af2' ;;
    jni-sys-macros-0.4.1.crate) dir='jni-sys-macros-0.4.1'; checksum='38c0b942f458fe50cdac086d2f946512305e5631e720728f2a61aabcd47a6264' ;;
    jobserver-0.1.35.crate) dir='jobserver-0.1.35'; checksum='1c00acbd29eabad4a2392fa0e921c874934dbbf4194312ad20f04a0ed67a3cb3' ;;
    js-sys-0.3.103.crate) dir='js-sys-0.3.103'; checksum='53b44bfcdb3f8d5837a46dae1ca9660a837176eee74a28b229bc626816589102' ;;
    libbz2-rs-sys-0.2.5.crate) dir='libbz2-rs-sys-0.2.5'; checksum='34b357333733e8260735ba5894eb928c02ecc69c78715f01a8019e7fa7f2db4c' ;;
    libc-0.2.186.crate) dir='libc-0.2.186'; checksum='68ab91017fe16c622486840e4c83c9a37afeff978bd239b5293d61ece587de66' ;;
    linux-raw-sys-0.12.1.crate) dir='linux-raw-sys-0.12.1'; checksum='32a66949e030da00e8c7d4434b251670a91556f4144941d37452769c25d58a53' ;;
    litemap-0.8.2.crate) dir='litemap-0.8.2'; checksum='92daf443525c4cce67b150400bc2316076100ce0b3686209eb8cf3c31612e6f0' ;;
    log-0.4.33.crate) dir='log-0.4.33'; checksum='0ceec5bc11778974d1bcb055b18002eba7f4b3518b6a0081b3af5f21666da9ad' ;;
    lru-slab-0.1.2.crate) dir='lru-slab-0.1.2'; checksum='112b39cec0b298b6c1999fee3e31427f74f676e4cb9879ed1a121b43661a4154' ;;
    memchr-2.8.3.crate) dir='memchr-2.8.3'; checksum='cf8baf1c55e62ffcace7a9f06f4bd9cd3f0c4beb022d3b367256b91b87513d98' ;;
    memoffset-0.9.1.crate) dir='memoffset-0.9.1'; checksum='488016bfae457b036d996092f6cb448677611ce4449e970ceaf42695203f218a' ;;
    mio-1.2.2.crate) dir='mio-1.2.2'; checksum='30d65c71f1ce40ab09135ce117d742b9f8a19ff91a41a8b57ed50bc2de59c427' ;;
    num-0.4.3.crate) dir='num-0.4.3'; checksum='35bd024e8b2ff75562e5f34e7f4905839deb4b22955ef5e73d2fea1b9813cb23' ;;
    num-bigint-0.4.8.crate) dir='num-bigint-0.4.8'; checksum='c89e69e7e0f03bea5ef08013795c25018e101932225a656383bd384495ecc367' ;;
    num-complex-0.4.6.crate) dir='num-complex-0.4.6'; checksum='73f88a1307638156682bada9d7604135552957b7818057dcef22705b4d509495' ;;
    num-integer-0.1.46.crate) dir='num-integer-0.1.46'; checksum='7969661fd2958a5cb096e56c8e1ad0444ac2bbcd0061bd28660485a44879858f' ;;
    num-iter-0.1.46.crate) dir='num-iter-0.1.46'; checksum='c92800bd69a1eac91786bcfe9da64a897eb72911b8dc3095decbd07429e8048b' ;;
    num-rational-0.4.2.crate) dir='num-rational-0.4.2'; checksum='f83d14da390562dca69fc84082e73e548e1ad308d24accdedd2720017cb37824' ;;
    num-traits-0.2.19.crate) dir='num-traits-0.2.19'; checksum='071dfc062690e90b734c0b2273ce72ad0ffa95f0c74596bc250dcfd960262841' ;;
    once_cell-1.21.4.crate) dir='once_cell-1.21.4'; checksum='9f7c3e4beb33f85d45ae3e3a1792185706c8e16d043238c593331cc7cd313b50' ;;
    openssl-probe-0.2.1.crate) dir='openssl-probe-0.2.1'; checksum='7c87def4c32ab89d880effc9e097653c8da5d6ef28e6b539d313baaacfbafcbe' ;;
    ordered-stream-0.2.0.crate) dir='ordered-stream-0.2.0'; checksum='9aa2b01e1d916879f73a53d01d1d6cee68adbb31d6d9177a8cfce093cced1d50' ;;
    parking-2.2.1.crate) dir='parking-2.2.1'; checksum='f38d5652c16fde515bb1ecef450ab0f6a219d619a7274976324d5e377f7dceba' ;;
    percent-encoding-2.3.2.crate) dir='percent-encoding-2.3.2'; checksum='9b4f627cb1b25917193a259e49bdad08f671f8d9708acfd5fe0a8c1455d87220' ;;
    pin-project-lite-0.2.17.crate) dir='pin-project-lite-0.2.17'; checksum='a89322df9ebe1c1578d689c92318e070967d1042b512afbe49518723f4e6d5cd' ;;
    pkg-config-0.3.33.crate) dir='pkg-config-0.3.33'; checksum='19f132c84eca552bf34cab8ec81f1c1dcc229b811638f9d283dceabe58c5569e' ;;
    potential_utf-0.1.5.crate) dir='potential_utf-0.1.5'; checksum='0103b1cef7ec0cf76490e969665504990193874ea05c85ff9bab8b911d0a0564' ;;
    proc-macro-crate-3.5.0.crate) dir='proc-macro-crate-3.5.0'; checksum='e67ba7e9b2b56446f1d419b1d807906278ffa1a658a8a5d8a39dcb1f5a78614f' ;;
    proc-macro2-1.0.106.crate) dir='proc-macro2-1.0.106'; checksum='8fd00f0bb2e90d81d1044c2b32617f68fcb9fa3bb7640c23e9c748e53fb30934' ;;
    quinn-0.11.11.crate) dir='quinn-0.11.11'; checksum='0c1a41e437b6bbd489372cd4971de128e85c855f56c57f283d20ff016cf7c0a8' ;;
    quinn-proto-0.11.16.crate) dir='quinn-proto-0.11.16'; checksum='2f4bfc015262b9df63c8845072ce59068853ff5872180c2ce2f13038b970e560' ;;
    quinn-udp-0.5.15.crate) dir='quinn-udp-0.5.15'; checksum='35a133f956daabe89a61a685c2649f13d82d5aa4bd5d12d1277e1072a21c0694' ;;
    quote-1.0.46.crate) dir='quote-1.0.46'; checksum='dfbc457d0c7a0759a614551b11a6409e5951f6c7537be1f1b7682b9ae9230368' ;;
    r-efi-6.0.0.crate) dir='r-efi-6.0.0'; checksum='f8dcc9c7d52a811697d2151c701e0d08956f92b0e24136cf4cf27b57a6a0d9bf' ;;
    rand-0.10.2.crate) dir='rand-0.10.2'; checksum='c7f5fa3a058cd35567ef9bfa5e75732bee0f9e4c55fa90477bef2dfcdbc4be80' ;;
    rand_core-0.10.1.crate) dir='rand_core-0.10.1'; checksum='63b8176103e19a2643978565ca18b50549f6101881c443590420e4dc998a3c69' ;;
    rand_pcg-0.10.2.crate) dir='rand_pcg-0.10.2'; checksum='caa0f4137e1c0a72f4c651489402276c8e8e1cf081f3b0ba156d2cbeef09e86a' ;;
    reqwest-0.13.4.crate) dir='reqwest-0.13.4'; checksum='219c5811de6525e5416c7d5d53bb656d3afdbc6c5af816e0802bcfa42dbdc1c3' ;;
    ring-0.17.14.crate) dir='ring-0.17.14'; checksum='a4689e6c2294d81e88dc6261c768b63bc4fcdb852be6d1352498b114f61383b7' ;;
    rpassword-7.5.4.crate) dir='rpassword-7.5.4'; checksum='2da316a15f47e3d053de9cb2c439650bd8fa4aaeb9365f2e5f27f492ff73c196' ;;
    rtoolbox-0.0.5.crate) dir='rtoolbox-0.0.5'; checksum='50a0e551c1e27e1731aba276dbeaeac73f53c7cd34d1bda485d02bd1e0f36844' ;;
    rustc-hash-2.1.3.crate) dir='rustc-hash-2.1.3'; checksum='6b1e7f9a428571be2dc5bc0505c13fb6bf936822b894ec87abf8a08a4e51742d' ;;
    rustc_version-0.4.1.crate) dir='rustc_version-0.4.1'; checksum='cfcb3a22ef46e85b45de6ee7e79d063319ebb6594faafcf1c225ea92ab6e9b92' ;;
    rustix-1.1.4.crate) dir='rustix-1.1.4'; checksum='b6fe4565b9518b83ef4f91bb47ce29620ca828bd32cb7e408f0062e9930ba190' ;;
    rustls-0.23.42.crate) dir='rustls-0.23.42'; checksum='3c54fcab019b409d04215d3a17cb438fd7fbf192ee61461f20f4fe18704bc138' ;;
    rustls-native-certs-0.8.4.crate) dir='rustls-native-certs-0.8.4'; checksum='dab5152771c58876a2146916e53e35057e1a4dfa2b9df0f0305b07f611fdea4d' ;;
    rustls-pki-types-1.15.0.crate) dir='rustls-pki-types-1.15.0'; checksum='764899a24af3980067ee14bc143654f297b22eaebfe3c7b6b211920a5a59b046' ;;
    rustls-platform-verifier-0.7.0.crate) dir='rustls-platform-verifier-0.7.0'; checksum='26d1e2536ce4f35f4846aa13bff16bd0ff40157cdb14cc056c7b14ba41233ba0' ;;
    rustls-platform-verifier-android-0.1.1.crate) dir='rustls-platform-verifier-android-0.1.1'; checksum='f87165f0995f63a9fbeea62b64d10b4d9d8e78ec6d7d51fb2125fda7bb36788f' ;;
    rustls-webpki-0.103.13.crate) dir='rustls-webpki-0.103.13'; checksum='61c429a8649f110dddef65e2a5ad240f747e85f7758a6bccc7e5777bd33f756e' ;;
    rustversion-1.0.23.crate) dir='rustversion-1.0.23'; checksum='cf54715a573b99ac80df0bc206da022bcd442c974952c7b9720069370852e21f' ;;
    ryu-1.0.23.crate) dir='ryu-1.0.23'; checksum='9774ba4a74de5f7b1c1451ed6cd5285a32eddb5cccb8cc655a4e50009e06477f' ;;
    same-file-1.0.6.crate) dir='same-file-1.0.6'; checksum='93fc1dc3aaa9bfed95e02e6eadabb4baf7e3078b0bd1b4d7b6b0b68378900502' ;;
    schannel-0.1.29.crate) dir='schannel-0.1.29'; checksum='91c1b7e4904c873ef0710c1f407dde2e6287de2bebc1bbbf7d430bb7cbffd939' ;;
    secret-service-5.1.0.crate) dir='secret-service-5.1.0'; checksum='9a62d7f86047af0077255a29494136b9aaaf697c76ff70b8e49cded4e2623c14' ;;
    security-framework-3.7.0.crate) dir='security-framework-3.7.0'; checksum='b7f4bc775c73d9a02cde8bf7b2ec4c9d12743edf609006c7facc23998404cd1d' ;;
    security-framework-sys-2.17.0.crate) dir='security-framework-sys-2.17.0'; checksum='6ce2691df843ecc5d231c0b14ece2acc3efb62c0a398c7e1d875f3983ce020e3' ;;
    semver-1.0.28.crate) dir='semver-1.0.28'; checksum='8a7852d02fc848982e0c167ef163aaff9cd91dc640ba85e263cb1ce46fae51cd' ;;
    serde-1.0.228.crate) dir='serde-1.0.228'; checksum='9a8e94ea7f378bd32cbbd37198a4a91436180c5bb472411e48b5ec2e2124ae9e' ;;
    serde_core-1.0.228.crate) dir='serde_core-1.0.228'; checksum='41d385c7d4ca58e59fc732af25c3983b67ac852c1a25000afe1175de458b67ad' ;;
    serde_derive-1.0.228.crate) dir='serde_derive-1.0.228'; checksum='d540f220d3187173da220f885ab66608367b6574e925011a9353e4badda91d79' ;;
    serde_json-1.0.150.crate) dir='serde_json-1.0.150'; checksum='e8014e44b4736ed0538adeecded0fce2a272f22dc9578a7eb6b2d9993c74cfb9' ;;
    serde_repr-0.1.20.crate) dir='serde_repr-0.1.20'; checksum='175ee3e80ae9982737ca543e96133087cbd9a485eecc3bc4de9c1a37b47ea59c' ;;
    serde_urlencoded-0.7.1.crate) dir='serde_urlencoded-0.7.1'; checksum='d3491c14715ca2294c4d6a88f15e84739788c1d030eed8c110436aafdaa2f3fd' ;;
    sha1-0.11.0.crate) dir='sha1-0.11.0'; checksum='aacc4cc499359472b4abe1bf11d0b12e688af9a805fa5e3016f9a386dc2d0214' ;;
    sha2-0.10.9.crate) dir='sha2-0.10.9'; checksum='a7507d819769d01a365ab707794a4084392c824f54a7a6a7862f8c3d0892b283' ;;
    shlex-2.0.1.crate) dir='shlex-2.0.1'; checksum='f8fadd59c855ef2080decdef8ff161eb6661b86933c9d82e5ba29dc602a55aba' ;;
    signal-hook-registry-1.4.8.crate) dir='signal-hook-registry-1.4.8'; checksum='c4db69cba1110affc0e9f7bcd48bbf87b3f4fc7c61fc9155afd4c469eb3d6c1b' ;;
    simd_cesu8-1.1.1.crate) dir='simd_cesu8-1.1.1'; checksum='94f90157bb87cddf702797c5dadfa0be7d266cdf49e22da2fcaa32eff75b2c33' ;;
    simdutf8-0.1.5.crate) dir='simdutf8-0.1.5'; checksum='e3a9fe34e3e7a50316060351f37187a3f546bce95496156754b601a5fa71b76e' ;;
    slab-0.4.12.crate) dir='slab-0.4.12'; checksum='0c790de23124f9ab44544d7ac05d60440adc586479ce501c1d6d7da3cd8c9cf5' ;;
    smallvec-1.15.2.crate) dir='smallvec-1.15.2'; checksum='8ed6a63f02c8539c91a8685a86f4099661ba3da017932f6ebbea6de3f0fa7c90' ;;
    socket2-0.6.4.crate) dir='socket2-0.6.4'; checksum='52d1cfed4120b4d927bf7c0f86d2087a4a7d6027c906d9f9d525a80573b9be51' ;;
    stable_deref_trait-1.2.1.crate) dir='stable_deref_trait-1.2.1'; checksum='6ce2be8dc25455e1f91df71bfa12ad37d7af1092ae736f3a6cd0e37bc7810596' ;;
    strsim-0.11.1.crate) dir='strsim-0.11.1'; checksum='7da8b5736845d9f2fcb837ea5d9e2628564b3b043a70948a3f0b778838c5fb4f' ;;
    subtle-2.6.1.crate) dir='subtle-2.6.1'; checksum='13c2bddecc57b384dee18652358fb23172facb8a2c51ccc10d74c157bdea3292' ;;
    syn-2.0.118.crate) dir='syn-2.0.118'; checksum='1b9ae57f904213ebb649ce6895b8a66c66f0203b9319718f69a5612a065b1422' ;;
    sync_wrapper-1.0.2.crate) dir='sync_wrapper-1.0.2'; checksum='0bf256ce5efdfa370213c1dabab5935a12e49f2c58d15e9eac2870d3b4f27263' ;;
    synstructure-0.13.2.crate) dir='synstructure-0.13.2'; checksum='728a70f3dbaf5bab7f0c4b1ac8d7ae5ea60a4b5549c8a5914361c99147a709d2' ;;
    tempfile-3.27.0.crate) dir='tempfile-3.27.0'; checksum='32497e9a4c7b38532efcdebeef879707aa9f794296a4f0244f6f69e9bc8574bd' ;;
    terminal_size-0.4.4.crate) dir='terminal_size-0.4.4'; checksum='230a1b821ccbd75b185820a1f1ff7b14d21da1e442e22c0863ea5f08771a8874' ;;
    thiserror-2.0.18.crate) dir='thiserror-2.0.18'; checksum='4288b5bcbc7920c07a1149a35cf9590a2aa808e0bc1eafaade0b80947865fbc4' ;;
    thiserror-impl-2.0.18.crate) dir='thiserror-impl-2.0.18'; checksum='ebc4ee7f67670e9b64d05fa4253e753e016c6c95ff35b89b7941d6b856dec1d5' ;;
    tinystr-0.8.3.crate) dir='tinystr-0.8.3'; checksum='c8323304221c2a851516f22236c5722a72eaa19749016521d6dff0824447d96d' ;;
    tinyvec-1.12.0.crate) dir='tinyvec-1.12.0'; checksum='bb4ebadaa0af04fab11ae01eb5f9fdb5f9c5b875506e210e71c07873528baa7f' ;;
    tinyvec_macros-0.1.1.crate) dir='tinyvec_macros-0.1.1'; checksum='1f3ccbac311fea05f86f61904b462b55fb3df8837a366dfc601a0161d0532f20' ;;
    tokio-1.52.3.crate) dir='tokio-1.52.3'; checksum='8fc7f01b389ac15039e4dc9531aa973a135d7a4135281b12d7c1bc79fd57fffe' ;;
    tokio-rustls-0.26.4.crate) dir='tokio-rustls-0.26.4'; checksum='1729aa945f29d91ba541258c8df89027d5792d85a8841fb65e8bf0f4ede4ef61' ;;
    toml_datetime-1.1.1+spec-1.1.0.crate) dir='toml_datetime-1.1.1+spec-1.1.0'; checksum='3165f65f62e28e0115a00b2ebdd37eb6f3b641855f9d636d3cd4103767159ad7' ;;
    toml_edit-0.25.12+spec-1.1.0.crate) dir='toml_edit-0.25.12+spec-1.1.0'; checksum='d2153edc6955a6c354fad8f5efd38b6a8769bdccf9fe50f8e1329f81b0baa5d7' ;;
    toml_parser-1.1.2+spec-1.1.0.crate) dir='toml_parser-1.1.2+spec-1.1.0'; checksum='a2abe9b86193656635d2411dc43050282ca48aa31c2451210f4202550afb7526' ;;
    tower-0.5.3.crate) dir='tower-0.5.3'; checksum='ebe5ef63511595f1344e2d5cfa636d973292adc0eec1f0ad45fae9f0851ab1d4' ;;
    tower-http-0.6.11.crate) dir='tower-http-0.6.11'; checksum='4cfcf7e2740e6fc6d4d688b4ef00650406bb94adf4731e43c096c3a19fe40840' ;;
    tower-layer-0.3.3.crate) dir='tower-layer-0.3.3'; checksum='121c2a6cda46980bb0fcd1647ffaf6cd3fc79a013de288782836f6df9c48780e' ;;
    tower-service-0.3.3.crate) dir='tower-service-0.3.3'; checksum='8df9b6e13f2d32c91b9bd719c00d1958837bc7dec474d94952798cc8e69eeec3' ;;
    tracing-0.1.44.crate) dir='tracing-0.1.44'; checksum='63e71662fa4b2a2c3a26f570f037eb95bb1f85397f3cd8076caed2f026a6d100' ;;
    tracing-attributes-0.1.31.crate) dir='tracing-attributes-0.1.31'; checksum='7490cfa5ec963746568740651ac6781f701c9c5ea257c58e057f3ba8cf69e8da' ;;
    tracing-core-0.1.36.crate) dir='tracing-core-0.1.36'; checksum='db97caf9d906fbde555dd62fa95ddba9eecfd14cb388e4f491a66d74cd5fb79a' ;;
    try-lock-0.2.5.crate) dir='try-lock-0.2.5'; checksum='e421abadd41a4225275504ea4d6566923418b7f05506fbc9c0fe86ba7396114b' ;;
    typenum-1.20.1.crate) dir='typenum-1.20.1'; checksum='b6f5e870be6c3b371b77fe0ee0bafb859fa4964b4404c27de1d380043c4dda20' ;;
    uds_windows-1.2.1.crate) dir='uds_windows-1.2.1'; checksum='f2f6fb2847f6742cd76af783a2a2c49e9375d0a111c7bef6f71cd9e738c72d6e' ;;
    unicode-ident-1.0.24.crate) dir='unicode-ident-1.0.24'; checksum='e6e4313cd5fcd3dad5cafa179702e2b244f760991f45397d14d4ebf38247da75' ;;
    untrusted-0.9.0.crate) dir='untrusted-0.9.0'; checksum='8ecb6da28b8a351d773b68d5825ac39017e680750f980f3a1a85cd8dd28a47c1' ;;
    url-2.5.8.crate) dir='url-2.5.8'; checksum='ff67a8a4397373c3ef660812acab3268222035010ab8680ec4215f38ba3d0eed' ;;
    utf8_iter-1.0.4.crate) dir='utf8_iter-1.0.4'; checksum='b6c140620e7ffbb22c2dee59cafe6084a59b5ffc27a8859a5f0d494b5d52b6be' ;;
    uuid-1.23.5.crate) dir='uuid-1.23.5'; checksum='ea5fab0d6c3c01ae70085a09cb03d4c7a1d6314e2b3e075392783396d724ca0a' ;;
    version_check-0.9.5.crate) dir='version_check-0.9.5'; checksum='0b928f33d975fc6ad9f86c8f283853ad26bdd5b10b7f1542aa2fa15e2289105a' ;;
    walkdir-2.5.0.crate) dir='walkdir-2.5.0'; checksum='29790946404f91d9c5d06f9874efddea1dc06c5efe94541a7d6863108e3a5e4b' ;;
    want-0.3.1.crate) dir='want-0.3.1'; checksum='bfa7760aed19e106de2c7c0b581b509f2f25d3dacaf737cb82ac61bc6d760b0e' ;;
    wasi-0.11.1+wasi-snapshot-preview1.crate) dir='wasi-0.11.1+wasi-snapshot-preview1'; checksum='ccf3ec651a847eb01de73ccad15eb7d99f80485de043efb2f370cd654f4ea44b' ;;
    wasm-bindgen-0.2.126.crate) dir='wasm-bindgen-0.2.126'; checksum='4b067c0c11094aef6b7a801c1e34a26affafdf3d051dba08456b868789aaf9a4' ;;
    wasm-bindgen-futures-0.4.76.crate) dir='wasm-bindgen-futures-0.4.76'; checksum='c62df1340f32221cb9c54d6a27b030e3dba64361d4a95bed55f9aacb44da291d' ;;
    wasm-bindgen-macro-0.2.126.crate) dir='wasm-bindgen-macro-0.2.126'; checksum='167ce5e579f6bcf889c4f7175a8a5a585de84e8ff93976ce393efa5f2837aab1' ;;
    wasm-bindgen-macro-support-0.2.126.crate) dir='wasm-bindgen-macro-support-0.2.126'; checksum='f3997c7839262f4ef12cf90b818d6340c18e80f263f1a94bf157d0ec4420380e' ;;
    wasm-bindgen-shared-0.2.126.crate) dir='wasm-bindgen-shared-0.2.126'; checksum='dc1b4cb0cc549fcf58d7dfc081778139b3d283a081644e833e84682ad71cea24' ;;
    web-sys-0.3.103.crate) dir='web-sys-0.3.103'; checksum='8622dcb61c0bcc9fffa6938bed81210af2da9a7e4a1a834b2e37a59b6dfb6141' ;;
    web-time-1.1.0.crate) dir='web-time-1.1.0'; checksum='5a6580f308b1fad9207618087a65c04e7a10bc77e02c8e84e9b00dd4b12fa0bb' ;;
    webpki-root-certs-1.0.8.crate) dir='webpki-root-certs-1.0.8'; checksum='0d46a5a140e6f7afeccd8eae97eff335163939eac8b929834875168b29b3d267' ;;
    winapi-util-0.1.11.crate) dir='winapi-util-0.1.11'; checksum='c2a7b1c03c876122aa43f3020e6c3c3ee5c05081c9a00739faf7503aeba10d22' ;;
    windows-link-0.2.1.crate) dir='windows-link-0.2.1'; checksum='f0805222e57f7521d6a62e36fa9163bc891acd422f971defe97d64e70d0a4fe5' ;;
    windows-sys-0.52.0.crate) dir='windows-sys-0.52.0'; checksum='282be5f36a8ce781fad8c8ae18fa3f9beff57ec1b52cb3de0789201425d9a33d' ;;
    windows-sys-0.59.0.crate) dir='windows-sys-0.59.0'; checksum='1e38bc4d79ed67fd075bcc251a1c39b32a1776bbe92e5bef1f0bf1f8c531853b' ;;
    windows-sys-0.61.2.crate) dir='windows-sys-0.61.2'; checksum='ae137229bcbd6cdf0f7b80a31df61766145077ddf49416a728b02cb3921ff3fc' ;;
    windows-targets-0.52.6.crate) dir='windows-targets-0.52.6'; checksum='9b724f72796e036ab90c1021d4780d4d3d648aca59e491e6b98e725b84e99973' ;;
    windows_aarch64_gnullvm-0.52.6.crate) dir='windows_aarch64_gnullvm-0.52.6'; checksum='32a4622180e7a0ec044bb555404c800bc9fd9ec262ec147edd5989ccd0c02cd3' ;;
    windows_aarch64_msvc-0.52.6.crate) dir='windows_aarch64_msvc-0.52.6'; checksum='09ec2a7bb152e2252b53fa7803150007879548bc709c039df7627cabbd05d469' ;;
    windows_i686_gnu-0.52.6.crate) dir='windows_i686_gnu-0.52.6'; checksum='8e9b5ad5ab802e97eb8e295ac6720e509ee4c243f69d781394014ebfe8bbfa0b' ;;
    windows_i686_gnullvm-0.52.6.crate) dir='windows_i686_gnullvm-0.52.6'; checksum='0eee52d38c090b3caa76c563b86c3a4bd71ef1a819287c19d586d7334ae8ed66' ;;
    windows_i686_msvc-0.52.6.crate) dir='windows_i686_msvc-0.52.6'; checksum='240948bc05c5e7c6dabba28bf89d89ffce3e303022809e73deaefe4f6ec56c66' ;;
    windows_x86_64_gnu-0.52.6.crate) dir='windows_x86_64_gnu-0.52.6'; checksum='147a5c80aabfbf0c7d901cb5895d1de30ef2907eb21fbbab29ca94c5b08b1a78' ;;
    windows_x86_64_gnullvm-0.52.6.crate) dir='windows_x86_64_gnullvm-0.52.6'; checksum='24d5b23dc417412679681396f2b49f3de8c1473deb516bd34410872eff51ed0d' ;;
    windows_x86_64_msvc-0.52.6.crate) dir='windows_x86_64_msvc-0.52.6'; checksum='589f6da84c646204747d1270a2a5661ea66ed1cced2631d546fdfb155959f9ec' ;;
    winnow-1.0.4.crate) dir='winnow-1.0.4'; checksum='23b97319f7b8343df12cc98938e5c3eb436064524c8d2b4e30a1d3a36eecdf81' ;;
    writeable-0.6.3.crate) dir='writeable-0.6.3'; checksum='1ffae5123b2d3fc086436f8834ae3ab053a283cfac8fe0a0b8eaae044768a4c4' ;;
    yoke-0.8.3.crate) dir='yoke-0.8.3'; checksum='709fe23a0424b6a435d82152b1bd3fdfb0833487d5fa90d05d42762a9891fef5' ;;
    yoke-derive-0.8.2.crate) dir='yoke-derive-0.8.2'; checksum='de844c262c8848816172cef550288e7dc6c7b7814b4ee56b3e1553f275f1858e' ;;
    zbus-5.17.0.crate) dir='zbus-5.17.0'; checksum='a28b97f866896a4be7aefd2b5a8e01bb6773d19a775d54ab28b4d094b9a4480e' ;;
    zbus_macros-5.17.0.crate) dir='zbus_macros-5.17.0'; checksum='5e05ad887425eecf5e8384dc2406a4a9313eb73468712fc1cdea362eb4fe0469' ;;
    zbus_names-4.3.3.crate) dir='zbus_names-4.3.3'; checksum='1039ca249fee9559680f3a9f05b55e0761fee51af4f6c1e7d8c1f31e549721d2' ;;
    zerofrom-0.1.8.crate) dir='zerofrom-0.1.8'; checksum='0ec05a11813ea801ff6d75110ad09cd0824ddba17dfe17128ea0d5f68e6c5272' ;;
    zerofrom-derive-0.1.7.crate) dir='zerofrom-derive-0.1.7'; checksum='11532158c46691caf0f2593ea8358fed6bbf68a0315e80aae9bd41fbade684a1' ;;
    zeroize-1.9.0.crate) dir='zeroize-1.9.0'; checksum='e13c156562582aa81c60cb29407084cdb54c4164760106ab78e6c5b0858cf64e' ;;
    zerotrie-0.2.4.crate) dir='zerotrie-0.2.4'; checksum='0f9152d31db0792fa83f70fb2f83148effb5c1f5b8c7686c3459e361d9bc20bf' ;;
    zerovec-0.11.6.crate) dir='zerovec-0.11.6'; checksum='90f911cbc359ab6af17377d242225f4d75119aec87ea711a880987b18cd7b239' ;;
    zerovec-derive-0.11.3.crate) dir='zerovec-derive-0.11.3'; checksum='625dc425cab0dca6dc3c3319506e6593dcb08a9f387ea3b284dbd52a92c40555' ;;
    zmij-1.0.23.crate) dir='zmij-1.0.23'; checksum='29666d0abbfad1e3dc4dcf6144730dd3a3ab225bbbdac83319345b1b44ccfc1b' ;;
    zvariant-5.13.0.crate) dir='zvariant-5.13.0'; checksum='7cf057bb00bf5c9ad77abb6147b0ca4818236a1858416e9d988e40d6322fefa7' ;;
    zvariant_derive-5.13.0.crate) dir='zvariant_derive-5.13.0'; checksum='8118ca6bda77bfc0ab51d660db0c955f2505eef854c9a449435bccb616933b31' ;;
    zvariant_utils-3.5.0.crate) dir='zvariant_utils-3.5.0'; checksum='90cb9383f9b45290407a1258b202d3f8f01db719eb60b4e4055c6375af4fc7c7' ;;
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

nix_shticker_book_unwritten = package(
  name='shticker_book_unwritten',
  version='1.3.1',
  source=origin(
    name='shticker_book_unwritten-1.3.1.tar.gz',
    sha256='1g71488ki3pdmfjljwc3qvq6wiv80qid6rkf09v618jhlaf1yr52',
    url='https://static.crates.io/crates/shticker_book_unwritten/1.3.1/download',
    recursive=True,
    directory=True,
  ),
  build_system=cargo_build_system,
  phases=cargo_build_system.phases.replace('build', (_BUILD,)),
  native_inputs=(
    nix_cargo,
    nix_nasm,
    nix_rustc_bootstrap,
  ),
  sources=(
    origin(
      name='aes-0.8.4.crate',
      sha256='1853796anlwp4kqim0s6wm1srl4ib621nm0cl2h3c8klsjkgfsdi',
      url='https://static.crates.io/crates/aes/aes-0.8.4.crate',
    ),
    origin(
      name='anstyle-1.0.14.crate',
      sha256='0030szmgj51fxkic1hpakxxgappxzwm6m154a3gfml83lq63l2wl',
      url='https://static.crates.io/crates/anstyle/anstyle-1.0.14.crate',
    ),
    origin(
      name='async-broadcast-0.7.2.crate',
      sha256='0ckmqcwyqwbl2cijk1y4r0vy60i89gqc86ijrxzz5f2m4yjqfnj3',
      url='https://static.crates.io/crates/async-broadcast/async-broadcast-0.7.2.crate',
    ),
    origin(
      name='async-recursion-1.1.1.crate',
      sha256='04ac4zh8qz2xjc79lmfi4jlqj5f92xjvfaqvbzwkizyqd4pl4hrv',
      url='https://static.crates.io/crates/async-recursion/async-recursion-1.1.1.crate',
    ),
    origin(
      name='async-trait-0.1.89.crate',
      sha256='1fsxxmz3rzx1prn1h3rs7kyjhkap60i7xvi0ldapkvbb14nssdch',
      url='https://static.crates.io/crates/async-trait/async-trait-0.1.89.crate',
    ),
    origin(
      name='atomic-waker-1.1.2.crate',
      sha256='1h5av1lw56m0jf0fd3bchxq8a30xv0b4wv8s4zkp4s0i7mfvs18m',
      url='https://static.crates.io/crates/atomic-waker/atomic-waker-1.1.2.crate',
    ),
    origin(
      name='autocfg-1.5.1.crate',
      sha256='0lqasy5i30flcgih1b50kvsk6z32g09r1q4ql7q81pj6228jy0zj',
      url='https://static.crates.io/crates/autocfg/autocfg-1.5.1.crate',
    ),
    origin(
      name='aws-lc-rs-1.17.1.crate',
      sha256='1b9j3rrl3bxi27y9qwfi5hm8h337q1hj4ab03jdxvrf7gy9xhhj3',
      url='https://static.crates.io/crates/aws-lc-rs/aws-lc-rs-1.17.1.crate',
    ),
    origin(
      name='aws-lc-sys-0.42.0.crate',
      sha256='0i0l6q3xf0p5v1raxd718ccxl06dviws9kpwyh97ll1im4fyp73d',
      url='https://static.crates.io/crates/aws-lc-sys/aws-lc-sys-0.42.0.crate',
    ),
    origin(
      name='base64-0.22.1.crate',
      sha256='1imqzgh7bxcikp5vx3shqvw9j09g9ly0xr0jma0q66i52r7jbcvj',
      url='https://static.crates.io/crates/base64/base64-0.22.1.crate',
    ),
    origin(
      name='bitflags-2.13.0.crate',
      sha256='1y239gpvl061rfvav7jds8mjs42kmwi39is7yx5d1qw3hvp8nf5l',
      url='https://static.crates.io/crates/bitflags/bitflags-2.13.0.crate',
    ),
    origin(
      name='block-buffer-0.10.4.crate',
      sha256='0w9sa2ypmrsqqvc20nhwr75wbb5cjr4kkyhpjm1z1lv2kdicfy1h',
      url='https://static.crates.io/crates/block-buffer/block-buffer-0.10.4.crate',
    ),
    origin(
      name='block-buffer-0.12.1.crate',
      sha256='1ak0cvmxz3yifqmzv6aba9606brsz7d5g3piv5xdcvjsx7dwgxnj',
      url='https://static.crates.io/crates/block-buffer/block-buffer-0.12.1.crate',
    ),
    origin(
      name='block-padding-0.3.3.crate',
      sha256='14wdad0r1qk5gmszxqd8cky6vx8qg7c153jv981mixzrpzmlz2d8',
      url='https://static.crates.io/crates/block-padding/block-padding-0.3.3.crate',
    ),
    origin(
      name='bumpalo-3.20.3.crate',
      sha256='0jc6va3nwcqikm7chnpdv1s87my3gs2j7g1sc7g3k91brg3arxbj',
      url='https://static.crates.io/crates/bumpalo/bumpalo-3.20.3.crate',
    ),
    origin(
      name='bytes-1.12.1.crate',
      sha256='017z19dpg4f942h051m7bpnzcgng042hhcpd7bmg7bjjqd42lrgw',
      url='https://static.crates.io/crates/bytes/bytes-1.12.1.crate',
    ),
    origin(
      name='bzip2-0.6.1.crate',
      sha256='0v1lgjxy944fdvsl97wmqs7f288crv7xddalk6y82jpk4jn3z9gk',
      url='https://static.crates.io/crates/bzip2/bzip2-0.6.1.crate',
    ),
    origin(
      name='cbc-0.1.2.crate',
      sha256='19l9y9ccv1ffg6876hshd123f2f8v7zbkc4nkckqycxf8fajmd96',
      url='https://static.crates.io/crates/cbc/cbc-0.1.2.crate',
    ),
    origin(
      name='cc-1.2.67.crate',
      sha256='0f0srhm5s5371nqk7dlini2knpfhml1hxcp18ksixwyhlxjx4zg1',
      url='https://static.crates.io/crates/cc/cc-1.2.67.crate',
    ),
    origin(
      name='cfg-if-1.0.4.crate',
      sha256='008q28ajc546z5p2hcwdnckmg0hia7rnx52fni04bwqkzyrghc4k',
      url='https://static.crates.io/crates/cfg-if/cfg-if-1.0.4.crate',
    ),
    origin(
      name='cfg_aliases-0.2.1.crate',
      sha256='092pxdc1dbgjb6qvh83gk56rkic2n2ybm4yvy76cgynmzi3zwfk1',
      url='https://static.crates.io/crates/cfg_aliases/cfg_aliases-0.2.1.crate',
    ),
    origin(
      name='chacha20-0.10.1.crate',
      sha256='108aajbvs3rwl4d0pdvq3p8ydy4pwh0rxy2z265ynwkflrmla96m',
      url='https://static.crates.io/crates/chacha20/chacha20-0.10.1.crate',
    ),
    origin(
      name='cipher-0.4.4.crate',
      sha256='1b9x9agg67xq5nq879z66ni4l08m6m3hqcshk37d4is4ysd3ngvp',
      url='https://static.crates.io/crates/cipher/cipher-0.4.4.crate',
    ),
    origin(
      name='clap-4.6.1.crate',
      sha256='0lcf88l7vlg796rrqr7wipbbmfa5sgsgx4211b7xmxxv8dz13nqx',
      url='https://static.crates.io/crates/clap/clap-4.6.1.crate',
    ),
    origin(
      name='clap_builder-4.6.0.crate',
      sha256='17q6np22yxhh5y5v53y4l31ps3hlaz45mvz2n2nicr7n3c056jki',
      url='https://static.crates.io/crates/clap_builder/clap_builder-4.6.0.crate',
    ),
    origin(
      name='clap_lex-1.1.0.crate',
      sha256='1ycqkpygnlqnndghhcxjb44lzl0nmgsia64x9581030yifxs7m68',
      url='https://static.crates.io/crates/clap_lex/clap_lex-1.1.0.crate',
    ),
    origin(
      name='cmake-0.1.58.crate',
      sha256='0y06zxw5sv1p5vvpp5rz1qwbrq7ccawrl09nqy5ahx1a5418mxy0',
      url='https://static.crates.io/crates/cmake/cmake-0.1.58.crate',
    ),
    origin(
      name='combine-4.6.7.crate',
      sha256='1z8rh8wp59gf8k23ar010phgs0wgf5i8cx4fg01gwcnzfn5k0nms',
      url='https://static.crates.io/crates/combine/combine-4.6.7.crate',
    ),
    origin(
      name='concurrent-queue-2.5.0.crate',
      sha256='0wrr3mzq2ijdkxwndhf79k952cp4zkz35ray8hvsxl96xrx1k82c',
      url='https://static.crates.io/crates/concurrent-queue/concurrent-queue-2.5.0.crate',
    ),
    origin(
      name='const-oid-0.10.2.crate',
      sha256='0p7m286mp8aai4sa72g7ji6qm0d4ns8wg4i4b2hj9p9615zm3vx6',
      url='https://static.crates.io/crates/const-oid/const-oid-0.10.2.crate',
    ),
    origin(
      name='core-foundation-0.10.1.crate',
      sha256='1xjns6dqf36rni2x9f47b65grxwdm20kwdg9lhmzdrrkwadcv9mj',
      url='https://static.crates.io/crates/core-foundation/core-foundation-0.10.1.crate',
    ),
    origin(
      name='core-foundation-sys-0.8.7.crate',
      sha256='12w8j73lazxmr1z0h98hf3z623kl8ms7g07jch7n4p8f9nwlhdkp',
      url='https://static.crates.io/crates/core-foundation-sys/core-foundation-sys-0.8.7.crate',
    ),
    origin(
      name='cpufeatures-0.2.17.crate',
      sha256='10023dnnaghhdl70xcds12fsx2b966sxbxjq5sxs49mvxqw5ivar',
      url='https://static.crates.io/crates/cpufeatures/cpufeatures-0.2.17.crate',
    ),
    origin(
      name='cpufeatures-0.3.0.crate',
      sha256='00fjhygsqmh4kbxxlb99mcsbspxcai6hjydv4c46pwb67wwl2alb',
      url='https://static.crates.io/crates/cpufeatures/cpufeatures-0.3.0.crate',
    ),
    origin(
      name='crossbeam-utils-0.8.22.crate',
      sha256='05vwf7pmjq8c8f3fp5qqdm0z3cnk4p62wi8spf0jms5yjnh3v031',
      url='https://static.crates.io/crates/crossbeam-utils/crossbeam-utils-0.8.22.crate',
    ),
    origin(
      name='crypto-common-0.1.7.crate',
      sha256='02nn2rhfy7kvdkdjl457q2z0mklcvj9h662xrq6dzhfialh2kj3q',
      url='https://static.crates.io/crates/crypto-common/crypto-common-0.1.7.crate',
    ),
    origin(
      name='crypto-common-0.2.2.crate',
      sha256='0lql5wjlrjkd3r0w32rwbgqfmgg84ms3h65ldnlckmkc3nb4qvnf',
      url='https://static.crates.io/crates/crypto-common/crypto-common-0.2.2.crate',
    ),
    origin(
      name='digest-0.10.7.crate',
      sha256='14p2n6ih29x81akj097lvz7wi9b6b9hvls0lwrv7b6xwyy0s5ncy',
      url='https://static.crates.io/crates/digest/digest-0.10.7.crate',
    ),
    origin(
      name='digest-0.11.3.crate',
      sha256='1hnmhd4rkybr11292w42pz9ppzx1h49glrhqg107k4s1b2xnvpgi',
      url='https://static.crates.io/crates/digest/digest-0.11.3.crate',
    ),
    origin(
      name='displaydoc-0.2.6.crate',
      sha256='0kyxwfbdmagd8afzb2pzja7wj8dhah7smxdsgw00iq8pa2jhmiqs',
      url='https://static.crates.io/crates/displaydoc/displaydoc-0.2.6.crate',
    ),
    origin(
      name='dunce-1.0.5.crate',
      sha256='04y8wwv3vvcqaqmqzssi6k0ii9gs6fpz96j5w9nky2ccsl23axwj',
      url='https://static.crates.io/crates/dunce/dunce-1.0.5.crate',
    ),
    origin(
      name='endi-1.1.1.crate',
      sha256='16a0076dx41vgrzzimm9clcym77h732czqjiajanmzvd1i1y5dv6',
      url='https://static.crates.io/crates/endi/endi-1.1.1.crate',
    ),
    origin(
      name='enumflags2-0.7.12.crate',
      sha256='1vzcskg4dca2jiflsfx1p9yw1fvgzcakcs7cpip0agl51ilgf9qh',
      url='https://static.crates.io/crates/enumflags2/enumflags2-0.7.12.crate',
    ),
    origin(
      name='enumflags2_derive-0.7.12.crate',
      sha256='09rqffacafl1b83ir55hrah9gza0x7pzjn6lr6jm76fzix6qmiv7',
      url='https://static.crates.io/crates/enumflags2_derive/enumflags2_derive-0.7.12.crate',
    ),
    origin(
      name='equivalent-1.0.2.crate',
      sha256='03swzqznragy8n0x31lqc78g2af054jwivp7lkrbrc0khz74lyl7',
      url='https://static.crates.io/crates/equivalent/equivalent-1.0.2.crate',
    ),
    origin(
      name='errno-0.3.14.crate',
      sha256='1szgccmh8vgryqyadg8xd58mnwwicf39zmin3bsn63df2wbbgjir',
      url='https://static.crates.io/crates/errno/errno-0.3.14.crate',
    ),
    origin(
      name='event-listener-5.4.1.crate',
      sha256='1asnp3agbr8shcl001yd935m167ammyi8hnvl0q1ycajryn6cfz1',
      url='https://static.crates.io/crates/event-listener/event-listener-5.4.1.crate',
    ),
    origin(
      name='event-listener-strategy-0.5.4.crate',
      sha256='14rv18av8s7n8yixg38bxp5vg2qs394rl1w052by5npzmbgz7scb',
      url='https://static.crates.io/crates/event-listener-strategy/event-listener-strategy-0.5.4.crate',
    ),
    origin(
      name='fastrand-2.4.1.crate',
      sha256='1mnqxxnxvd69ma9mczabpbbsgwlhd6l78yv3vd681453a9s247wz',
      url='https://static.crates.io/crates/fastrand/fastrand-2.4.1.crate',
    ),
    origin(
      name='find-msvc-tools-0.1.9.crate',
      sha256='10nmi0qdskq6l7zwxw5g56xny7hb624iki1c39d907qmfh3vrbjv',
      url='https://static.crates.io/crates/find-msvc-tools/find-msvc-tools-0.1.9.crate',
    ),
    origin(
      name='form_urlencoded-1.2.2.crate',
      sha256='1kqzb2qn608rxl3dws04zahcklpplkd5r1vpabwga5l50d2v4k6b',
      url='https://static.crates.io/crates/form_urlencoded/form_urlencoded-1.2.2.crate',
    ),
    origin(
      name='fs_extra-1.3.0.crate',
      sha256='075i25z70j2mz9r7i9p9r521y8xdj81q7skslyb7zhqnnw33fw22',
      url='https://static.crates.io/crates/fs_extra/fs_extra-1.3.0.crate',
    ),
    origin(
      name='futures-channel-0.3.32.crate',
      sha256='07fcyzrmbmh7fh4ainilf1s7gnwvnk07phdq77jkb9fpa2ffifq7',
      url='https://static.crates.io/crates/futures-channel/futures-channel-0.3.32.crate',
    ),
    origin(
      name='futures-core-0.3.32.crate',
      sha256='07bbvwjbm5g2i330nyr1kcvjapkmdqzl4r6mqv75ivvjaa0m0d3y',
      url='https://static.crates.io/crates/futures-core/futures-core-0.3.32.crate',
    ),
    origin(
      name='futures-io-0.3.32.crate',
      sha256='063pf5m6vfmyxj74447x8kx9q8zj6m9daamj4hvf49yrg9fs7jyf',
      url='https://static.crates.io/crates/futures-io/futures-io-0.3.32.crate',
    ),
    origin(
      name='futures-lite-2.6.1.crate',
      sha256='1ba4dg26sc168vf60b1a23dv1d8rcf3v3ykz2psb7q70kxh113pp',
      url='https://static.crates.io/crates/futures-lite/futures-lite-2.6.1.crate',
    ),
    origin(
      name='futures-macro-0.3.32.crate',
      sha256='0ys4b1lk7s0bsj29pv42bxsaavalch35rprp64s964p40c1bfdg8',
      url='https://static.crates.io/crates/futures-macro/futures-macro-0.3.32.crate',
    ),
    origin(
      name='futures-sink-0.3.32.crate',
      sha256='14q8ml7hn5a6gyy9ri236j28kh0svqmrk4gcg0wh26rkazhm95y3',
      url='https://static.crates.io/crates/futures-sink/futures-sink-0.3.32.crate',
    ),
    origin(
      name='futures-task-0.3.32.crate',
      sha256='14s3vqf8llz3kjza33vn4ixg6kwxp61xrysn716h0cwwsnri2xq3',
      url='https://static.crates.io/crates/futures-task/futures-task-0.3.32.crate',
    ),
    origin(
      name='futures-util-0.3.32.crate',
      sha256='1mn60lw5kh32hz9isinjlpw34zx708fk5q1x0m40n6g6jq9a971q',
      url='https://static.crates.io/crates/futures-util/futures-util-0.3.32.crate',
    ),
    origin(
      name='generic-array-0.14.7.crate',
      sha256='16lyyrzrljfq424c3n8kfwkqihlimmsg5nhshbbp48np3yjrqr45',
      url='https://static.crates.io/crates/generic-array/generic-array-0.14.7.crate',
    ),
    origin(
      name='getrandom-0.2.17.crate',
      sha256='1l2ac6jfj9xhpjjgmcx6s1x89bbnw9x6j9258yy6xjkzpq0bqapz',
      url='https://static.crates.io/crates/getrandom/getrandom-0.2.17.crate',
    ),
    origin(
      name='getrandom-0.4.3.crate',
      sha256='16b0202fkdwz3p2cyll82dv24ljbn0wiyy829v4lwbkbflyqh3ih',
      url='https://static.crates.io/crates/getrandom/getrandom-0.4.3.crate',
    ),
    origin(
      name='hashbrown-0.17.1.crate',
      sha256='0jmqz7i4yl6cm7rbn0i2ffkfrmwi6xkmzkaldr2v8bcsx2v0jngd',
      url='https://static.crates.io/crates/hashbrown/hashbrown-0.17.1.crate',
    ),
    origin(
      name='hex-0.4.3.crate',
      sha256='0w1a4davm1lgzpamwnba907aysmlrnygbqmfis2mqjx5m552a93z',
      url='https://static.crates.io/crates/hex/hex-0.4.3.crate',
    ),
    origin(
      name='hkdf-0.12.4.crate',
      sha256='1xxxzcarz151p1b858yn5skmhyrvn8fs4ivx5km3i1kjmnr8wpvv',
      url='https://static.crates.io/crates/hkdf/hkdf-0.12.4.crate',
    ),
    origin(
      name='hmac-0.12.1.crate',
      sha256='0pmbr069sfg76z7wsssfk5ddcqd9ncp79fyz6zcm6yn115yc6jbc',
      url='https://static.crates.io/crates/hmac/hmac-0.12.1.crate',
    ),
    origin(
      name='http-1.4.2.crate',
      sha256='09b4p8fiivkg7wm0b59fyrn1jkm7px298ci7zb9igz6n647gaw39',
      url='https://static.crates.io/crates/http/http-1.4.2.crate',
    ),
    origin(
      name='http-body-1.1.0.crate',
      sha256='0b5wj0rdj8p03k20q8x0jy249amg2db919fnmh7zcrgf2clqyana',
      url='https://static.crates.io/crates/http-body/http-body-1.1.0.crate',
    ),
    origin(
      name='http-body-util-0.1.4.crate',
      sha256='1wizkqx9a75x8v5lm7cawpammz8sfvd7cngnkp34wkcfl3b1zx79',
      url='https://static.crates.io/crates/http-body-util/http-body-util-0.1.4.crate',
    ),
    origin(
      name='httparse-1.10.1.crate',
      sha256='11ycd554bw2dkgw0q61xsa7a4jn1wb1xbfacmf3dbwsikvkkvgvd',
      url='https://static.crates.io/crates/httparse/httparse-1.10.1.crate',
    ),
    origin(
      name='hybrid-array-0.4.13.crate',
      sha256='133c3dg885v2i2xllzq42cjg93z7zdmajz431zjys7rc2g2md0w1',
      url='https://static.crates.io/crates/hybrid-array/hybrid-array-0.4.13.crate',
    ),
    origin(
      name='hyper-1.10.1.crate',
      sha256='1624nwrh1ci34psqcl3q8q266kha8kd6fmqjj14qck49l59iqa2m',
      url='https://static.crates.io/crates/hyper/hyper-1.10.1.crate',
    ),
    origin(
      name='hyper-rustls-0.27.9.crate',
      sha256='03vfnsm873wsp1dk0q85nxvk7w6syp8c2m5bcdjcyfgg4786ijik',
      url='https://static.crates.io/crates/hyper-rustls/hyper-rustls-0.27.9.crate',
    ),
    origin(
      name='hyper-util-0.1.20.crate',
      sha256='186zdc58hmm663csmjvrzgkr6jdh93sfmi3q2pxi57gcaqjpqm4n',
      url='https://static.crates.io/crates/hyper-util/hyper-util-0.1.20.crate',
    ),
    origin(
      name='icu_collections-2.2.0.crate',
      sha256='070r7xd0pynm0hnc1v2jzlbxka6wf50f81wybf9xg0y82v6x3119',
      url='https://static.crates.io/crates/icu_collections/icu_collections-2.2.0.crate',
    ),
    origin(
      name='icu_locale_core-2.2.0.crate',
      sha256='0a9cmin5w1x3bg941dlmgszn33qgq428k7qiqn5did72ndi9n8cj',
      url='https://static.crates.io/crates/icu_locale_core/icu_locale_core-2.2.0.crate',
    ),
    origin(
      name='icu_normalizer-2.2.0.crate',
      sha256='1d7krxr0xpc4x9635k1100a24nh0nrc59n65j6yk6gbfkplmwvn5',
      url='https://static.crates.io/crates/icu_normalizer/icu_normalizer-2.2.0.crate',
    ),
    origin(
      name='icu_normalizer_data-2.2.0.crate',
      sha256='0f5d5d5fhhr9937m2z6z38fzh6agf14z24kwlr6lyczafypf0fys',
      url='https://static.crates.io/crates/icu_normalizer_data/icu_normalizer_data-2.2.0.crate',
    ),
    origin(
      name='icu_properties-2.2.0.crate',
      sha256='1pkh3s837808cbwxvfagwc28cvwrz2d9h5rl02jwrhm51ryvdqxy',
      url='https://static.crates.io/crates/icu_properties/icu_properties-2.2.0.crate',
    ),
    origin(
      name='icu_properties_data-2.2.0.crate',
      sha256='052awny0qwkbcbpd5jg2cd7vl5ry26pq4hz1nfsgf10c3qhbnawf',
      url='https://static.crates.io/crates/icu_properties_data/icu_properties_data-2.2.0.crate',
    ),
    origin(
      name='icu_provider-2.2.0.crate',
      sha256='08dl8pxbwr8zsz4c5vphqb7xw0hykkznwi4rw7bk6pwb3krlr70k',
      url='https://static.crates.io/crates/icu_provider/icu_provider-2.2.0.crate',
    ),
    origin(
      name='idna-1.1.0.crate',
      sha256='1pp4n7hppm480zcx411dsv9wfibai00wbpgnjj4qj0xa7kr7a21v',
      url='https://static.crates.io/crates/idna/idna-1.1.0.crate',
    ),
    origin(
      name='idna_adapter-1.2.2.crate',
      sha256='0557p76l8hj35r9zn1yv7c6x1c0qbrsffmg80n0yy8361ly3fs6b',
      url='https://static.crates.io/crates/idna_adapter/idna_adapter-1.2.2.crate',
    ),
    origin(
      name='indexmap-2.14.0.crate',
      sha256='1na9z6f0d5pkjr1lgsni470v98gv2r7c41j8w48skr089x2yjrnl',
      url='https://static.crates.io/crates/indexmap/indexmap-2.14.0.crate',
    ),
    origin(
      name='inout-0.1.4.crate',
      sha256='008xfl1jn9rxsq19phnhbimccf4p64880jmnpg59wqi07kk117w7',
      url='https://static.crates.io/crates/inout/inout-0.1.4.crate',
    ),
    origin(
      name='ipnet-2.12.0.crate',
      sha256='1qpq2y0asyv0jppw7zww9y96fpnpinwap8a0phhqqgyy3znnz3yr',
      url='https://static.crates.io/crates/ipnet/ipnet-2.12.0.crate',
    ),
    origin(
      name='itoa-1.0.18.crate',
      sha256='10jnd1vpfkb8kj38rlkn2a6k02afvj3qmw054dfpzagrpl6achlg',
      url='https://static.crates.io/crates/itoa/itoa-1.0.18.crate',
    ),
    origin(
      name='jni-0.22.4.crate',
      sha256='161lza8gz071h22pgyqyx4n91ixd691z2dbb1pq2g97k5i49mzay',
      url='https://static.crates.io/crates/jni/jni-0.22.4.crate',
    ),
    origin(
      name='jni-macros-0.22.4.crate',
      sha256='18v02mcn5c7mb2yw6r930xg6ynsn7hwkxv8z2kdhn3qprjn0j0d0',
      url='https://static.crates.io/crates/jni-macros/jni-macros-0.22.4.crate',
    ),
    origin(
      name='jni-sys-0.4.1.crate',
      sha256='1wlahx6f2zhczdjqyn8mk7kshb8x5vsd927sn3lvw41rrf47ldy6',
      url='https://static.crates.io/crates/jni-sys/jni-sys-0.4.1.crate',
    ),
    origin(
      name='jni-sys-macros-0.4.1.crate',
      sha256='0r32gbabrak15a7p487765b5wc0jcna2yv88mk6m1zjqyi1bkh1q',
      url='https://static.crates.io/crates/jni-sys-macros/jni-sys-macros-0.4.1.crate',
    ),
    origin(
      name='jobserver-0.1.35.crate',
      sha256='1crwgbb0wjph42ni4hqryjxlv4vlr0hyk81g76id9fpa56ysq00w',
      url='https://static.crates.io/crates/jobserver/jobserver-0.1.35.crate',
    ),
    origin(
      name='js-sys-0.3.103.crate',
      sha256='00lib0b6hqmw56r2hjp7xrv730qacslirbkdlhvmi39zvgy4pd2k',
      url='https://static.crates.io/crates/js-sys/js-sys-0.3.103.crate',
    ),
    origin(
      name='libbz2-rs-sys-0.2.5.crate',
      sha256='0k6vyakpz7h1m00mywbqkk3fq0lcjbmr8n5s6l3jds1k6wrmgcrl',
      url='https://static.crates.io/crates/libbz2-rs-sys/libbz2-rs-sys-0.2.5.crate',
    ),
    origin(
      name='libc-0.2.186.crate',
      sha256='0rnyhzjyqq9x56skkllbjzzzwym3r61lq3l4hqj64v71gw0r3av8',
      url='https://static.crates.io/crates/libc/libc-0.2.186.crate',
    ),
    origin(
      name='linux-raw-sys-0.12.1.crate',
      sha256='0lwasljrqxjjfk9l2j8lyib1babh2qjlnhylqzl01nihw14nk9ij',
      url='https://static.crates.io/crates/linux-raw-sys/linux-raw-sys-0.12.1.crate',
    ),
    origin(
      name='litemap-0.8.2.crate',
      sha256='1w7628bc7wwcxc4n4s5kw0610xk06710nh2hn5kwwk2wa91z9nlj',
      url='https://static.crates.io/crates/litemap/litemap-0.8.2.crate',
    ),
    origin(
      name='log-0.4.33.crate',
      sha256='1bd9dmk22pxgnf0h0slba6rz99zb0a0b2mdhpk8p92bp26ycbvhc',
      url='https://static.crates.io/crates/log/log-0.4.33.crate',
    ),
    origin(
      name='lru-slab-0.1.2.crate',
      sha256='0m2139k466qj3bnpk66bwivgcx3z88qkxvlzk70vd65jq373jaqi',
      url='https://static.crates.io/crates/lru-slab/lru-slab-0.1.2.crate',
    ),
    origin(
      name='memchr-2.8.3.crate',
      sha256='161xa63ipfanf8v3nb82xd5hqgydv55nzw59wyngqbz6alfaz2yg',
      url='https://static.crates.io/crates/memchr/memchr-2.8.3.crate',
    ),
    origin(
      name='memoffset-0.9.1.crate',
      sha256='12i17wh9a9plx869g7j4whf62xw68k5zd4k0k5nh6ys5mszid028',
      url='https://static.crates.io/crates/memoffset/memoffset-0.9.1.crate',
    ),
    origin(
      name='mio-1.2.2.crate',
      sha256='09y4b7gc42ymgssshh8sz6gs3y5r8bbigqaw2c4snh6fy5qmrmih',
      url='https://static.crates.io/crates/mio/mio-1.2.2.crate',
    ),
    origin(
      name='num-0.4.3.crate',
      sha256='08yb2fc1psig7pkzaplm495yp7c30m4pykpkwmi5bxrgid705g9m',
      url='https://static.crates.io/crates/num/num-0.4.3.crate',
    ),
    origin(
      name='num-bigint-0.4.8.crate',
      sha256='0ry3xjal8f5xhdinani268ci13h14mf7j4w0y1gflfzhw3knk7n8',
      url='https://static.crates.io/crates/num-bigint/num-bigint-0.4.8.crate',
    ),
    origin(
      name='num-complex-0.4.6.crate',
      sha256='15cla16mnw12xzf5g041nxbjjm9m85hdgadd5dl5d0b30w9qmy3k',
      url='https://static.crates.io/crates/num-complex/num-complex-0.4.6.crate',
    ),
    origin(
      name='num-integer-0.1.46.crate',
      sha256='13w5g54a9184cqlbsq80rnxw4jj4s0d8wv75jsq5r2lms8gncsbr',
      url='https://static.crates.io/crates/num-integer/num-integer-0.1.46.crate',
    ),
    origin(
      name='num-iter-0.1.46.crate',
      sha256='12q4x0lp9l6bvsak1p5q24lvfzl99ak9vzmwhqbwksm1d6yh0a69',
      url='https://static.crates.io/crates/num-iter/num-iter-0.1.46.crate',
    ),
    origin(
      name='num-rational-0.4.2.crate',
      sha256='093qndy02817vpgcqjnj139im3jl7vkq4h68kykdqqh577d18ggq',
      url='https://static.crates.io/crates/num-rational/num-rational-0.4.2.crate',
    ),
    origin(
      name='num-traits-0.2.19.crate',
      sha256='0h984rhdkkqd4ny9cif7y2azl3xdfb7768hb9irhpsch4q3gq787',
      url='https://static.crates.io/crates/num-traits/num-traits-0.2.19.crate',
    ),
    origin(
      name='once_cell-1.21.4.crate',
      sha256='0l1v676wf71kjg2khch4dphwh1jp3291ffiymr2mvy1kxd5kwz4z',
      url='https://static.crates.io/crates/once_cell/once_cell-1.21.4.crate',
    ),
    origin(
      name='openssl-probe-0.2.1.crate',
      sha256='1gpwpb7smfhkscwvbri8xzbab39wcnby1jgz1s49vf1aqgsdx1vw',
      url='https://static.crates.io/crates/openssl-probe/openssl-probe-0.2.1.crate',
    ),
    origin(
      name='ordered-stream-0.2.0.crate',
      sha256='0l0xxp697q7wiix1gnfn66xsss7fdhfivl2k7bvpjs4i3lgb18ls',
      url='https://static.crates.io/crates/ordered-stream/ordered-stream-0.2.0.crate',
    ),
    origin(
      name='parking-2.2.1.crate',
      sha256='1fnfgmzkfpjd69v4j9x737b1k8pnn054bvzcn5dm3pkgq595d3gk',
      url='https://static.crates.io/crates/parking/parking-2.2.1.crate',
    ),
    origin(
      name='percent-encoding-2.3.2.crate',
      sha256='083jv1ai930azvawz2khv7w73xh8mnylk7i578cifndjn5y64kwv',
      url='https://static.crates.io/crates/percent-encoding/percent-encoding-2.3.2.crate',
    ),
    origin(
      name='pin-project-lite-0.2.17.crate',
      sha256='1kfmwvs271si96zay4mm8887v5khw0c27jc9srw1a75ykvgj54x8',
      url='https://static.crates.io/crates/pin-project-lite/pin-project-lite-0.2.17.crate',
    ),
    origin(
      name='pkg-config-0.3.33.crate',
      sha256='17jnqmcbxsnwhg9gjf0nh6dj5k0x3hgwi3mb9krjnmfa9v435w8r',
      url='https://static.crates.io/crates/pkg-config/pkg-config-0.3.33.crate',
    ),
    origin(
      name='potential_utf-0.1.5.crate',
      sha256='0r0518fr32xbkgzqap509s3r60cr0iancsg9j1jgf37cyz7b20q1',
      url='https://static.crates.io/crates/potential_utf/potential_utf-0.1.5.crate',
    ),
    origin(
      name='proc-macro-crate-3.5.0.crate',
      sha256='0kv1g1d1zjwxlgcaba2qlshzyy32j03xic8rskqlcr5mnblsfyz6',
      url='https://static.crates.io/crates/proc-macro-crate/proc-macro-crate-3.5.0.crate',
    ),
    origin(
      name='proc-macro2-1.0.106.crate',
      sha256='0d09nczyaj67x4ihqr5p7gxbkz38gxhk4asc0k8q23g9n85hzl4g',
      url='https://static.crates.io/crates/proc-macro2/proc-macro2-1.0.106.crate',
    ),
    origin(
      name='quinn-0.11.11.crate',
      sha256='1a60yxn03zr07ll7zianby2mrs18w4frgm1c6y4x9fxn6zj426hc',
      url='https://static.crates.io/crates/quinn/quinn-0.11.11.crate',
    ),
    origin(
      name='quinn-proto-0.11.16.crate',
      sha256='0q75f2wkhc7iw8n0q63jb3zm7206b7774l44r1ixzfb2a80zqjrg',
      url='https://static.crates.io/crates/quinn-proto/quinn-proto-0.11.16.crate',
    ),
    origin(
      name='quinn-udp-0.5.15.crate',
      sha256='15063ji7443y4z8i4pdxlid2vn0kkxjc51d6c6dfiaysavwk789m',
      url='https://static.crates.io/crates/quinn-udp/quinn-udp-0.5.15.crate',
    ),
    origin(
      name='quote-1.0.46.crate',
      sha256='0s034glrlav8nzqy2yskqzv52ncy82k126sm2jk5j1vs1iylbg6z',
      url='https://static.crates.io/crates/quote/quote-1.0.46.crate',
    ),
    origin(
      name='r-efi-6.0.0.crate',
      sha256='1gyrl2k5fyzj9k7kchg2n296z5881lg7070msabid09asp3wkp7q',
      url='https://static.crates.io/crates/r-efi/r-efi-6.0.0.crate',
    ),
    origin(
      name='rand-0.10.2.crate',
      sha256='105yqkdzqbgggd3r1yjm9jg0zvibfdsmxylvxxkmblwc0lxgmxf7',
      url='https://static.crates.io/crates/rand/rand-0.10.2.crate',
    ),
    origin(
      name='rand_core-0.10.1.crate',
      sha256='0s9wiacxrr100icl7i41308gcj85nlcclrc5jx1jd6p10dhigf33',
      url='https://static.crates.io/crates/rand_core/rand_core-0.10.1.crate',
    ),
    origin(
      name='rand_pcg-0.10.2.crate',
      sha256='0sp817pvwb3d2nxb1ww1y0f8x3kc4w198j2iqvs742hwgq9z986a',
      url='https://static.crates.io/crates/rand_pcg/rand_pcg-0.10.2.crate',
    ),
    origin(
      name='reqwest-0.13.4.crate',
      sha256='1hy1plns9krbh3h1dy2sdjygsfkdcnxm6pbxdi0ya9b5vq8mi711',
      url='https://static.crates.io/crates/reqwest/reqwest-0.13.4.crate',
    ),
    origin(
      name='ring-0.17.14.crate',
      sha256='1dw32gv19ccq4hsx3ribhpdzri1vnrlcfqb2vj41xn4l49n9ws54',
      url='https://static.crates.io/crates/ring/ring-0.17.14.crate',
    ),
    origin(
      name='rpassword-7.5.4.crate',
      sha256='15n1fgzr5x17bwp5ydmrmr5gmn0bclww9clwvr9x1qs7byhid8rd',
      url='https://static.crates.io/crates/rpassword/rpassword-7.5.4.crate',
    ),
    origin(
      name='rtoolbox-0.0.5.crate',
      sha256='0i38yghd2ayhhnjbvl9lrp3m6gy7xbmdnxm2mcqifzp2q58yb82h',
      url='https://static.crates.io/crates/rtoolbox/rtoolbox-0.0.5.crate',
    ),
    origin(
      name='rustc-hash-2.1.3.crate',
      sha256='0bbla578m87qmf3yr55q49l97gxn7z0ha1dwqlnvwwc58ad7y7kb',
      url='https://static.crates.io/crates/rustc-hash/rustc-hash-2.1.3.crate',
    ),
    origin(
      name='rustc_version-0.4.1.crate',
      sha256='14lvdsmr5si5qbqzrajgb6vfn69k0sfygrvfvr2mps26xwi3mjyg',
      url='https://static.crates.io/crates/rustc_version/rustc_version-0.4.1.crate',
    ),
    origin(
      name='rustix-1.1.4.crate',
      sha256='14511f9yjqh0ix07xjrjpllah3325774gfwi9zpq72sip5jlbzmn',
      url='https://static.crates.io/crates/rustix/rustix-1.1.4.crate',
    ),
    origin(
      name='rustls-0.23.42.crate',
      sha256='0f619dq1izpl40glcqgfjbqzpmwg8g5iffjx4429sh4v06mzqm1w',
      url='https://static.crates.io/crates/rustls/rustls-0.23.42.crate',
    ),
    origin(
      name='rustls-native-certs-0.8.4.crate',
      sha256='0kgazl8zc1sv63qg179bz96ilzh56lzfa5k92ji7d265f4kibdfs',
      url='https://static.crates.io/crates/rustls-native-certs/rustls-native-certs-0.8.4.crate',
    ),
    origin(
      name='rustls-pki-types-1.15.0.crate',
      sha256='0imhb5d0m4hinavcgqxzmqpb55zjahv19g0lxrkh167k9ai9jj3n',
      url='https://static.crates.io/crates/rustls-pki-types/rustls-pki-types-1.15.0.crate',
    ),
    origin(
      name='rustls-platform-verifier-0.7.0.crate',
      sha256='181v4d0vl53vdh2wq56vghal1zyhdgqvy4xa8r45zwz4di9y5l96',
      url='https://static.crates.io/crates/rustls-platform-verifier/rustls-platform-verifier-0.7.0.crate',
    ),
    origin(
      name='rustls-platform-verifier-android-0.1.1.crate',
      sha256='13vq6sxsgz9547xm2zbdxiw8x7ad1g8n8ax6xvxsjqszk7q6awgq',
      url='https://static.crates.io/crates/rustls-platform-verifier-android/rustls-platform-verifier-android-0.1.1.crate',
    ),
    origin(
      name='rustls-webpki-0.103.13.crate',
      sha256='0vkm7z9pnxz5qz66p2kmyy2pwx0g4jnsbqk5xzfhs4czcjl2ki31',
      url='https://static.crates.io/crates/rustls-webpki/rustls-webpki-0.103.13.crate',
    ),
    origin(
      name='rustversion-1.0.23.crate',
      sha256='07z2a843fs80fawwflj9jwn49k9b0bd0dhhbvy0ar69vaxd72m6g',
      url='https://static.crates.io/crates/rustversion/rustversion-1.0.23.crate',
    ),
    origin(
      name='ryu-1.0.23.crate',
      sha256='0zs70sg00l2fb9jwrf6cbkdyscjs53anrvai2hf7npyyfi5blx4p',
      url='https://static.crates.io/crates/ryu/ryu-1.0.23.crate',
    ),
    origin(
      name='same-file-1.0.6.crate',
      sha256='00h5j1w87dmhnvbv9l8bic3y7xxsnjmssvifw2ayvgx9mb1ivz4k',
      url='https://static.crates.io/crates/same-file/same-file-1.0.6.crate',
    ),
    origin(
      name='schannel-0.1.29.crate',
      sha256='0ffrzz5vf2s3gnzvphgb5gg8fqifvryl07qcf7q3x1scj3jbghci',
      url='https://static.crates.io/crates/schannel/schannel-0.1.29.crate',
    ),
    origin(
      name='secret-service-5.1.0.crate',
      sha256='051wcbid9plwwjw71zvngilszamr6r0ljaas4mvh1bs7c3wdfqls',
      url='https://static.crates.io/crates/secret-service/secret-service-5.1.0.crate',
    ),
    origin(
      name='security-framework-3.7.0.crate',
      sha256='07fd0j29j8yczb3hd430vwz784lx9knb5xwbvqna1nbkbivvrx5p',
      url='https://static.crates.io/crates/security-framework/security-framework-3.7.0.crate',
    ),
    origin(
      name='security-framework-sys-2.17.0.crate',
      sha256='1qr0w0y9iwvmv3hwg653q1igngnc5b74xcf0679cbv23z0fnkqkc',
      url='https://static.crates.io/crates/security-framework-sys/security-framework-sys-2.17.0.crate',
    ),
    origin(
      name='semver-1.0.28.crate',
      sha256='1kaimrpy876bcgi8bfj0qqfxk77zm9iz2zhn1hp9hj685z854y4a',
      url='https://static.crates.io/crates/semver/semver-1.0.28.crate',
    ),
    origin(
      name='serde-1.0.228.crate',
      sha256='17mf4hhjxv5m90g42wmlbc61hdhlm6j9hwfkpcnd72rpgzm993ls',
      url='https://static.crates.io/crates/serde/serde-1.0.228.crate',
    ),
    origin(
      name='serde_core-1.0.228.crate',
      sha256='1bb7id2xwx8izq50098s5j2sqrrvk31jbbrjqygyan6ask3qbls1',
      url='https://static.crates.io/crates/serde_core/serde_core-1.0.228.crate',
    ),
    origin(
      name='serde_derive-1.0.228.crate',
      sha256='0y8xm7fvmr2kjcd029g9fijpndh8csv5m20g4bd76w8qschg4h6m',
      url='https://static.crates.io/crates/serde_derive/serde_derive-1.0.228.crate',
    ),
    origin(
      name='serde_json-1.0.150.crate',
      sha256='1ffgfhy9kndjnrz8lmy95pr758p2zk8dxv6yi99x0vkkni24w0g8',
      url='https://static.crates.io/crates/serde_json/serde_json-1.0.150.crate',
    ),
    origin(
      name='serde_repr-0.1.20.crate',
      sha256='1755gss3f6lwvv23pk7fhnjdkjw7609rcgjlr8vjg6791blf6php',
      url='https://static.crates.io/crates/serde_repr/serde_repr-0.1.20.crate',
    ),
    origin(
      name='serde_urlencoded-0.7.1.crate',
      sha256='1zgklbdaysj3230xivihs30qi5vkhigg323a9m62k8jwf4a1qjfk',
      url='https://static.crates.io/crates/serde_urlencoded/serde_urlencoded-0.7.1.crate',
    ),
    origin(
      name='sha1-0.11.0.crate',
      sha256='05025pf8d8zr2qq5xyh5m3wqls1fn7813gz1mfs7551mk724rk5a',
      url='https://static.crates.io/crates/sha1/sha1-0.11.0.crate',
    ),
    origin(
      name='sha2-0.10.9.crate',
      sha256='10xjj843v31ghsksd9sl9y12qfc48157j1xpb8v1ml39jy0psl57',
      url='https://static.crates.io/crates/sha2/sha2-0.10.9.crate',
    ),
    origin(
      name='shlex-2.0.1.crate',
      sha256='1fjsll1cd7d2bcpdij9kd6w62rpbc7qqzvydvs021vsmr1cxvypq',
      url='https://static.crates.io/crates/shlex/shlex-2.0.1.crate',
    ),
    origin(
      name='signal-hook-registry-1.4.8.crate',
      sha256='06vc7pmnki6lmxar3z31gkyg9cw7py5x9g7px70gy2hil75nkny4',
      url='https://static.crates.io/crates/signal-hook-registry/signal-hook-registry-1.4.8.crate',
    ),
    origin(
      name='simd_cesu8-1.1.1.crate',
      sha256='0crcbgvyycmazji2vqj9vxn2czdyl3gxmicp4xqdzkc7pdbh3ycl',
      url='https://static.crates.io/crates/simd_cesu8/simd_cesu8-1.1.1.crate',
    ),
    origin(
      name='simdutf8-0.1.5.crate',
      sha256='0vmpf7xaa0dnaikib5jlx6y4dxd3hxqz6l830qb079g7wcsgxag3',
      url='https://static.crates.io/crates/simdutf8/simdutf8-0.1.5.crate',
    ),
    origin(
      name='slab-0.4.12.crate',
      sha256='1xcwik6s6zbd3lf51kkrcicdq2j4c1fw0yjdai2apy9467i0sy8c',
      url='https://static.crates.io/crates/slab/slab-0.4.12.crate',
    ),
    origin(
      name='smallvec-1.15.2.crate',
      sha256='143wzbqf6vgapdp2z4qpl0yvlqcn17s8cnk8m28rqly808zsdmlf',
      url='https://static.crates.io/crates/smallvec/smallvec-1.15.2.crate',
    ),
    origin(
      name='socket2-0.6.4.crate',
      sha256='0ldyp5rhba15spwxj1n94xh7sjks1398c3vwpwkxkd1087nwzlaj',
      url='https://static.crates.io/crates/socket2/socket2-0.6.4.crate',
    ),
    origin(
      name='stable_deref_trait-1.2.1.crate',
      sha256='15h5h73ppqyhdhx6ywxfj88azmrpml9gl6zp3pwy2malqa6vxqkc',
      url='https://static.crates.io/crates/stable_deref_trait/stable_deref_trait-1.2.1.crate',
    ),
    origin(
      name='strsim-0.11.1.crate',
      sha256='0kzvqlw8hxqb7y598w1s0hxlnmi84sg5vsipp3yg5na5d1rvba3x',
      url='https://static.crates.io/crates/strsim/strsim-0.11.1.crate',
    ),
    origin(
      name='subtle-2.6.1.crate',
      sha256='14ijxaymghbl1p0wql9cib5zlwiina7kall6w7g89csprkgbvhhk',
      url='https://static.crates.io/crates/subtle/subtle-2.6.1.crate',
    ),
    origin(
      name='syn-2.0.118.crate',
      sha256='08hlbc32lqd5d67p26ck7chg0rkclsw9as6f96vfn4s2j1zyb6hv',
      url='https://static.crates.io/crates/syn/syn-2.0.118.crate',
    ),
    origin(
      name='sync_wrapper-1.0.2.crate',
      sha256='0qvjyasd6w18mjg5xlaq5jgy84jsjfsvmnn12c13gypxbv75dwhb',
      url='https://static.crates.io/crates/sync_wrapper/sync_wrapper-1.0.2.crate',
    ),
    origin(
      name='synstructure-0.13.2.crate',
      sha256='1lh9lx3r3jb18f8sbj29am5hm9jymvbwh6jb1izsnnxgvgrp12kj',
      url='https://static.crates.io/crates/synstructure/synstructure-0.13.2.crate',
    ),
    origin(
      name='tempfile-3.27.0.crate',
      sha256='1gblhnyfjsbg9wjg194n89wrzah7jy3yzgnyzhp56f3v9jd7wj9j',
      url='https://static.crates.io/crates/tempfile/tempfile-3.27.0.crate',
    ),
    origin(
      name='terminal_size-0.4.4.crate',
      sha256='0x4839vhhpzacc42rqj2wjhivlhlggzz3890b0c5pmyb3j11n2i3',
      url='https://static.crates.io/crates/terminal_size/terminal_size-0.4.4.crate',
    ),
    origin(
      name='thiserror-2.0.18.crate',
      sha256='1i7vcmw9900bvsmay7mww04ahahab7wmr8s925xc083rpjybb222',
      url='https://static.crates.io/crates/thiserror/thiserror-2.0.18.crate',
    ),
    origin(
      name='thiserror-impl-2.0.18.crate',
      sha256='1mf1vrbbimj1g6dvhdgzjmn6q09yflz2b92zs1j9n3k7cxzyxi7b',
      url='https://static.crates.io/crates/thiserror-impl/thiserror-impl-2.0.18.crate',
    ),
    origin(
      name='tinystr-0.8.3.crate',
      sha256='0vfr8x285w6zsqhna0a9jyhylwiafb2kc8pj2qaqaahw48236cn8',
      url='https://static.crates.io/crates/tinystr/tinystr-0.8.3.crate',
    ),
    origin(
      name='tinyvec-1.12.0.crate',
      sha256='0zxaid976y60f4722vjhfnwcbydmzpwva7p03aqzl15gl3dblkmv',
      url='https://static.crates.io/crates/tinyvec/tinyvec-1.12.0.crate',
    ),
    origin(
      name='tinyvec_macros-0.1.1.crate',
      sha256='081gag86208sc3y6sdkshgw3vysm5d34p431dzw0bshz66ncng0z',
      url='https://static.crates.io/crates/tinyvec_macros/tinyvec_macros-0.1.1.crate',
    ),
    origin(
      name='tokio-1.52.3.crate',
      sha256='1zpzazypkg61sw91na1m85x5s4rsjym335fwwhwm1hcs70dz1iwg',
      url='https://static.crates.io/crates/tokio/tokio-1.52.3.crate',
    ),
    origin(
      name='tokio-rustls-0.26.4.crate',
      sha256='0qggwknz9w4bbsv1z158hlnpkm97j3w8v31586jipn99byaala8p',
      url='https://static.crates.io/crates/tokio-rustls/tokio-rustls-0.26.4.crate',
    ),
    origin(
      name='toml_datetime-1.1.1+spec-1.1.0.crate',
      sha256='1mws2mkkf46l7inn77azhm0vdwxngv9vsbhbl0ah33p2c9gzcr9i',
      url='https://static.crates.io/crates/toml_datetime/toml_datetime-1.1.1+spec-1.1.0.crate',
    ),
    origin(
      name='toml_edit-0.25.12+spec-1.1.0.crate',
      sha256='1mx5paq837rjw7w51zprrjynk1vaig9yzxfqz9ac79jmd7f3w5fj',
      url='https://static.crates.io/crates/toml_edit/toml_edit-0.25.12+spec-1.1.0.crate',
    ),
    origin(
      name='toml_parser-1.1.2+spec-1.1.0.crate',
      sha256='09kmzc55a0j21whm290wlf5a8b18a0qc87a1s8sncrckc6wfkax2',
      url='https://static.crates.io/crates/toml_parser/toml_parser-1.1.2+spec-1.1.0.crate',
    ),
    origin(
      name='tower-0.5.3.crate',
      sha256='1m5i3a2z1sgs8nnz1hgfq2nr4clpdmizlp1d9qsg358ma5iyzrgb',
      url='https://static.crates.io/crates/tower/tower-0.5.3.crate',
    ),
    origin(
      name='tower-http-0.6.11.crate',
      sha256='0h08wjgs3hwnq11iwwzlmnabn1h4cl0fzd48svaccvqffkiggz2c',
      url='https://static.crates.io/crates/tower-http/tower-http-0.6.11.crate',
    ),
    origin(
      name='tower-layer-0.3.3.crate',
      sha256='03kq92fdzxin51w8iqix06dcfgydyvx7yr6izjq0p626v9n2l70j',
      url='https://static.crates.io/crates/tower-layer/tower-layer-0.3.3.crate',
    ),
    origin(
      name='tower-service-0.3.3.crate',
      sha256='1hzfkvkci33ra94xjx64vv3pp0sq346w06fpkcdwjcid7zhvdycd',
      url='https://static.crates.io/crates/tower-service/tower-service-0.3.3.crate',
    ),
    origin(
      name='tracing-0.1.44.crate',
      sha256='006ilqkg1lmfdh3xhg3z762izfwmxcvz0w7m4qx2qajbz9i1drv3',
      url='https://static.crates.io/crates/tracing/tracing-0.1.44.crate',
    ),
    origin(
      name='tracing-attributes-0.1.31.crate',
      sha256='1np8d77shfvz0n7camx2bsf1qw0zg331lra0hxb4cdwnxjjwz43l',
      url='https://static.crates.io/crates/tracing-attributes/tracing-attributes-0.1.31.crate',
    ),
    origin(
      name='tracing-core-0.1.36.crate',
      sha256='16mpbz6p8vd6j7sf925k9k8wzvm9vdfsjbynbmaxxyq6v7wwm5yv',
      url='https://static.crates.io/crates/tracing-core/tracing-core-0.1.36.crate',
    ),
    origin(
      name='try-lock-0.2.5.crate',
      sha256='0jqijrrvm1pyq34zn1jmy2vihd4jcrjlvsh4alkjahhssjnsn8g4',
      url='https://static.crates.io/crates/try-lock/try-lock-0.2.5.crate',
    ),
    origin(
      name='typenum-1.20.1.crate',
      sha256='086s9ly0906kw5yw41249fba97w5zfxf03pyfwdkffvcprqfixdn',
      url='https://static.crates.io/crates/typenum/typenum-1.20.1.crate',
    ),
    origin(
      name='uds_windows-1.2.1.crate',
      sha256='0vidqwwfgn8wyzvbxiqil787b4wyqjia50zpdbbjqx7n8wlgpxpj',
      url='https://static.crates.io/crates/uds_windows/uds_windows-1.2.1.crate',
    ),
    origin(
      name='unicode-ident-1.0.24.crate',
      sha256='0xfs8y1g7syl2iykji8zk5hgfi5jw819f5zsrbaxmlzwsly33r76',
      url='https://static.crates.io/crates/unicode-ident/unicode-ident-1.0.24.crate',
    ),
    origin(
      name='untrusted-0.9.0.crate',
      sha256='1ha7ib98vkc538x0z60gfn0fc5whqdd85mb87dvisdcaifi6vjwf',
      url='https://static.crates.io/crates/untrusted/untrusted-0.9.0.crate',
    ),
    origin(
      name='url-2.5.8.crate',
      sha256='1v8f7nx3hpr1qh76if0a04sj08k86amsq4h8cvpw6wvk76jahrzz',
      url='https://static.crates.io/crates/url/url-2.5.8.crate',
    ),
    origin(
      name='utf8_iter-1.0.4.crate',
      sha256='1gmna9flnj8dbyd8ba17zigrp9c4c3zclngf5lnb5yvz1ri41hdn',
      url='https://static.crates.io/crates/utf8_iter/utf8_iter-1.0.4.crate',
    ),
    origin(
      name='uuid-1.23.5.crate',
      sha256='02na4kbrccvqj99hfgib9qqxd8f7sh1wn2as11qaw09wdh6snpza',
      url='https://static.crates.io/crates/uuid/uuid-1.23.5.crate',
    ),
    origin(
      name='version_check-0.9.5.crate',
      sha256='0nhhi4i5x89gm911azqbn7avs9mdacw2i3vcz3cnmz3mv4rqz4hb',
      url='https://static.crates.io/crates/version_check/version_check-0.9.5.crate',
    ),
    origin(
      name='walkdir-2.5.0.crate',
      sha256='0jsy7a710qv8gld5957ybrnc07gavppp963gs32xk4ag8130jy99',
      url='https://static.crates.io/crates/walkdir/walkdir-2.5.0.crate',
    ),
    origin(
      name='want-0.3.1.crate',
      sha256='03hbfrnvqqdchb5kgxyavb9jabwza0dmh2vw5kg0dq8rxl57d9xz',
      url='https://static.crates.io/crates/want/want-0.3.1.crate',
    ),
    origin(
      name='wasi-0.11.1+wasi-snapshot-preview1.crate',
      sha256='0jx49r7nbkbhyfrfyhz0bm4817yrnxgd3jiwwwfv0zl439jyrwyc',
      url='https://static.crates.io/crates/wasi/wasi-0.11.1+wasi-snapshot-preview1.crate',
    ),
    origin(
      name='wasm-bindgen-0.2.126.crate',
      sha256='197rma4qg1kb8l4bl7857pgszzval8s1w740g9myyjh92467q1jb',
      url='https://static.crates.io/crates/wasm-bindgen/wasm-bindgen-0.2.126.crate',
    ),
    origin(
      name='wasm-bindgen-futures-0.4.76.crate',
      sha256='0799v92cpaprapnmpaflc51sdnz362q2fsjdqnwiq8ij1wsg2bf6',
      url='https://static.crates.io/crates/wasm-bindgen-futures/wasm-bindgen-futures-0.4.76.crate',
    ),
    origin(
      name='wasm-bindgen-macro-0.2.126.crate',
      sha256='1cda6wl5zyiy7777cfgrix7fhpaqba55l5zpqj4zig7ng7jyaz0n',
      url='https://static.crates.io/crates/wasm-bindgen-macro/wasm-bindgen-macro-0.2.126.crate',
    ),
    origin(
      name='wasm-bindgen-macro-support-0.2.126.crate',
      sha256='03iq412frl2py55skwb3ya08xha0cf6q22zr5kqlwbr675w7r6gk',
      url='https://static.crates.io/crates/wasm-bindgen-macro-support/wasm-bindgen-macro-support-0.2.126.crate',
    ),
    origin(
      name='wasm-bindgen-shared-0.2.126.crate',
      sha256='097a3kbjls447s1lwr41l21x5crrh5vq3h6zsxccz7slrjq4q6yw',
      url='https://static.crates.io/crates/wasm-bindgen-shared/wasm-bindgen-shared-0.2.126.crate',
    ),
    origin(
      name='web-sys-0.3.103.crate',
      sha256='0hb1zdnrp99p5r5q66jagsddmwha460yv2wklvzrzk0b3jvdq8l6',
      url='https://static.crates.io/crates/web-sys/web-sys-0.3.103.crate',
    ),
    origin(
      name='web-time-1.1.0.crate',
      sha256='1fx05yqx83dhx628wb70fyy10yjfq1jpl20qfqhdkymi13rq0ras',
      url='https://static.crates.io/crates/web-time/web-time-1.1.0.crate',
    ),
    origin(
      name='webpki-root-certs-1.0.8.crate',
      sha256='0ryjnclqn5km921jkff8x8wkj5imygprgblfrpnazxz682hsaihd',
      url='https://static.crates.io/crates/webpki-root-certs/webpki-root-certs-1.0.8.crate',
    ),
    origin(
      name='winapi-util-0.1.11.crate',
      sha256='08hdl7mkll7pz8whg869h58c1r9y7in0w0pk8fm24qc77k0b39y2',
      url='https://static.crates.io/crates/winapi-util/winapi-util-0.1.11.crate',
    ),
    origin(
      name='windows-link-0.2.1.crate',
      sha256='1rag186yfr3xx7piv5rg8b6im2dwcf8zldiflvb22xbzwli5507h',
      url='https://static.crates.io/crates/windows-link/windows-link-0.2.1.crate',
    ),
    origin(
      name='windows-sys-0.52.0.crate',
      sha256='0gd3v4ji88490zgb6b5mq5zgbvwv7zx1ibn8v3x83rwcdbryaar8',
      url='https://static.crates.io/crates/windows-sys/windows-sys-0.52.0.crate',
    ),
    origin(
      name='windows-sys-0.59.0.crate',
      sha256='0fw5672ziw8b3zpmnbp9pdv1famk74f1l9fcbc3zsrzdg56vqf0y',
      url='https://static.crates.io/crates/windows-sys/windows-sys-0.59.0.crate',
    ),
    origin(
      name='windows-sys-0.61.2.crate',
      sha256='1z7k3y9b6b5h52kid57lvmvm05362zv1v8w0gc7xyv5xphlp44xf',
      url='https://static.crates.io/crates/windows-sys/windows-sys-0.61.2.crate',
    ),
    origin(
      name='windows-targets-0.52.6.crate',
      sha256='0wwrx625nwlfp7k93r2rra568gad1mwd888h1jwnl0vfg5r4ywlv',
      url='https://static.crates.io/crates/windows-targets/windows-targets-0.52.6.crate',
    ),
    origin(
      name='windows_aarch64_gnullvm-0.52.6.crate',
      sha256='1lrcq38cr2arvmz19v32qaggvj8bh1640mdm9c2fr877h0hn591j',
      url='https://static.crates.io/crates/windows_aarch64_gnullvm/windows_aarch64_gnullvm-0.52.6.crate',
    ),
    origin(
      name='windows_aarch64_msvc-0.52.6.crate',
      sha256='0sfl0nysnz32yyfh773hpi49b1q700ah6y7sacmjbqjjn5xjmv09',
      url='https://static.crates.io/crates/windows_aarch64_msvc/windows_aarch64_msvc-0.52.6.crate',
    ),
    origin(
      name='windows_i686_gnu-0.52.6.crate',
      sha256='02zspglbykh1jh9pi7gn8g1f97jh1rrccni9ivmrfbl0mgamm6wf',
      url='https://static.crates.io/crates/windows_i686_gnu/windows_i686_gnu-0.52.6.crate',
    ),
    origin(
      name='windows_i686_gnullvm-0.52.6.crate',
      sha256='0rpdx1537mw6slcpqa0rm3qixmsb79nbhqy5fsm3q2q9ik9m5vhf',
      url='https://static.crates.io/crates/windows_i686_gnullvm/windows_i686_gnullvm-0.52.6.crate',
    ),
    origin(
      name='windows_i686_msvc-0.52.6.crate',
      sha256='0rkcqmp4zzmfvrrrx01260q3xkpzi6fzi2x2pgdcdry50ny4h294',
      url='https://static.crates.io/crates/windows_i686_msvc/windows_i686_msvc-0.52.6.crate',
    ),
    origin(
      name='windows_x86_64_gnu-0.52.6.crate',
      sha256='0y0sifqcb56a56mvn7xjgs8g43p33mfqkd8wj1yhrgxzma05qyhl',
      url='https://static.crates.io/crates/windows_x86_64_gnu/windows_x86_64_gnu-0.52.6.crate',
    ),
    origin(
      name='windows_x86_64_gnullvm-0.52.6.crate',
      sha256='03gda7zjx1qh8k9nnlgb7m3w3s1xkysg55hkd1wjch8pqhyv5m94',
      url='https://static.crates.io/crates/windows_x86_64_gnullvm/windows_x86_64_gnullvm-0.52.6.crate',
    ),
    origin(
      name='windows_x86_64_msvc-0.52.6.crate',
      sha256='1v7rb5cibyzx8vak29pdrk8nx9hycsjs4w0jgms08qk49jl6v7sq',
      url='https://static.crates.io/crates/windows_x86_64_msvc/windows_x86_64_msvc-0.52.6.crate',
    ),
    origin(
      name='winnow-1.0.4.crate',
      sha256='10fzxipa7lx16172p3aca9j60hzbqgjki2f95kqksd5qywcp7f93',
      url='https://static.crates.io/crates/winnow/winnow-1.0.4.crate',
    ),
    origin(
      name='writeable-0.6.3.crate',
      sha256='1i54d13h9bpap2hf13xcry1s4lxh7ap3923g8f3c0grd7c9fbyhz',
      url='https://static.crates.io/crates/writeable/writeable-0.6.3.crate',
    ),
    origin(
      name='yoke-0.8.3.crate',
      sha256='1xgyj6c2lxj2bp891ynmhws87c6z7yyv2li1v0ss9di40hxf57vh',
      url='https://static.crates.io/crates/yoke/yoke-0.8.3.crate',
    ),
    origin(
      name='yoke-derive-0.8.2.crate',
      sha256='13l5y5sz4lqm7rmyakjbh6vwgikxiql51xfff9hq2j485hk4r16y',
      url='https://static.crates.io/crates/yoke-derive/yoke-derive-0.8.2.crate',
    ),
    origin(
      name='zbus-5.17.0.crate',
      sha256='03j8ljwr9l5l52mm8pbpkb8p6rxv0675lazxmvklnsl9cvw9g2x2',
      url='https://static.crates.io/crates/zbus/zbus-5.17.0.crate',
    ),
    origin(
      name='zbus_macros-5.17.0.crate',
      sha256='0s84zss2wdparp0jywb86jvkwcd9lh329p44hdgczvi5fj4as1ay',
      url='https://static.crates.io/crates/zbus_macros/zbus_macros-5.17.0.crate',
    ),
    origin(
      name='zbus_names-4.3.3.crate',
      sha256='1li1jxa1xwy1v3kw3xpl3bjzwq87bsshb7rs1xl5k5gfkwjclf8h',
      url='https://static.crates.io/crates/zbus_names/zbus_names-4.3.3.crate',
    ),
    origin(
      name='zerofrom-0.1.8.crate',
      sha256='0wjjdj7gdmd0iq91gzkxl7dlv0nhkk80l4bmdpzh3a1yh48mmh0f',
      url='https://static.crates.io/crates/zerofrom/zerofrom-0.1.8.crate',
    ),
    origin(
      name='zerofrom-derive-0.1.7.crate',
      sha256='18c4wsnznhdxx6m80piil1lbyszdiwsshgjrybqcm4b6qic22lqi',
      url='https://static.crates.io/crates/zerofrom-derive/zerofrom-derive-0.1.7.crate',
    ),
    origin(
      name='zeroize-1.9.0.crate',
      sha256='0kpnij2v1ig6g2mhc0bnci0lrdfdhiq40afbc0fahajqc9jiag71',
      url='https://static.crates.io/crates/zeroize/zeroize-1.9.0.crate',
    ),
    origin(
      name='zerotrie-0.2.4.crate',
      sha256='1gr0pkcn3qsr6in6iixqyp0vbzwf2j1jzyvh7yl2yydh3p9m548g',
      url='https://static.crates.io/crates/zerotrie/zerotrie-0.2.4.crate',
    ),
    origin(
      name='zerovec-0.11.6.crate',
      sha256='0fdjsy6b31q9i0d73sl7xjd12xadbwi45lkpfgqnmasrqg5i3ych',
      url='https://static.crates.io/crates/zerovec/zerovec-0.11.6.crate',
    ),
    origin(
      name='zerovec-derive-0.11.3.crate',
      sha256='0m85qj92mmfvhjra6ziqky5b1p4kcmp5069k7kfadp5hr8jw8pb2',
      url='https://static.crates.io/crates/zerovec-derive/zerovec-derive-0.11.3.crate',
    ),
    origin(
      name='zmij-1.0.23.crate',
      sha256='06zwri21nnrl34rwinmvbciap8yk1mrl8qfg9pff7lgspc56sri9',
      url='https://static.crates.io/crates/zmij/zmij-1.0.23.crate',
    ),
    origin(
      name='zvariant-5.13.0.crate',
      sha256='19zg5wrdch4fk2fnwhaq31m26628raq4fqdvgbbrlp5z02xmgw3w',
      url='https://static.crates.io/crates/zvariant/zvariant-5.13.0.crate',
    ),
    origin(
      name='zvariant_derive-5.13.0.crate',
      sha256='0c9vjcbbdk2v8d4s9jalz3p0a9azjl6dnq6na6mw1gvpv9mwl641',
      url='https://static.crates.io/crates/zvariant_derive/zvariant_derive-5.13.0.crate',
    ),
    origin(
      name='zvariant_utils-3.5.0.crate',
      sha256='1iy79yppaqsw0pjb8q7b36vivw7qsc1b4n0jg9090lmlz61r7jwh',
      url='https://static.crates.io/crates/zvariant_utils/zvariant_utils-3.5.0.crate',
    ),
  ),
  impure_host_toolchain=True,
  synopsis='Minimal CLI launcher for the Toontown Rewritten MMORPG',
  home_page='https://github.com/JonathanHelianthicusDoe/shticker_book_unwritten',
  license='GPL-3.0-or-later',
)
