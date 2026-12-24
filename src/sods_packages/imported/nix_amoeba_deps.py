# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell
from sods_packages.imported.nix_almanah import nix_almanah_runtime

_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib/pkgconfig" "$out/include"
runtime=
while IFS='=' read -r name path; do
  if [ "$name" = "almanah-runtime" ]; then runtime=$path; fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$runtime" ]; then
  echo 'amoeba-deps: missing almanah-runtime input' >&2
  exit 1
fi
for file in "$runtime"/lib/*; do
  [ -e "$file" ] || continue
  if [ -d "$file" ] && [ ! -L "$file" ]; then continue; fi
  base=${file##*/}
  [ -e "$out/lib/$base" ] || ln -s "$file" "$out/lib/$base"
done
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  unpacked="$TMPDIR/$name"
  mkdir -p "$unpacked"
  dpkg-deb -x "$path" "$unpacked"
  if [ -d "$unpacked/usr/include" ]; then
    cp -a "$unpacked/usr/include/." "$out/include/"
  fi
  if [ -d "$unpacked/usr/lib/x86_64-linux-gnu" ]; then
    cp -a "$unpacked/usr/lib/x86_64-linux-gnu/." "$out/lib/"
  fi
  for directory in "$unpacked/usr/lib/x86_64-linux-gnu/pkgconfig" "$unpacked/usr/share/pkgconfig"; do
    if [ -d "$directory" ]; then
      cp -a "$directory"/*.pc "$out/lib/pkgconfig/" 2>/dev/null || true
    fi
  done
done <<EOF
${SODS_SOURCES:-}
EOF
chmod -R u+w "$out"
for file in "$out"/lib/*.so.*; do
  [ -e "$file" ] || [ -L "$file" ] || continue
  base=${file##*/}
  name=${base%%.so.*}
  if [ ! -e "$out/lib/$name.so" ]; then
    ln -s "$base" "$out/lib/$name.so"
  fi
done
for link in "$out"/lib/*; do
  if [ -L "$link" ] && [ ! -e "$link" ]; then
    rm -f "$link"
  fi
done
for pc in "$out"/lib/pkgconfig/*.pc; do
  [ -f "$pc" ] || continue
  sed -i \
    -e "s|^prefix=/usr$|prefix=$out|" \
    -e "s|^exec_prefix=/usr$|exec_prefix=$out|" \
    -e "s|^libdir=.*|libdir=$out/lib|" \
    -e "s|^includedir=.*|includedir=$out/include|" \
    -e "s|/usr/lib/x86_64-linux-gnu|$out/lib|g" \
    -e "s|/usr/include|$out/include|g" \
    -e "s|/usr/share|$out/share|g" \
    -e "/^Requires\.private:/d" \
    "$pc"
done'''
  )
)

_SOURCES = (
  ('libasound2-dev', '1bdw1cdr2r8dxngzwqpya0h2vwvf7z9634c8yr9dd6f72q8q5d70', 'https://archive.ubuntu.com/ubuntu/pool/main/a/alsa-lib/libasound2-dev_1.2.11-1ubuntu0.6_amd64.deb'),
  ('libasound2t64', '0bsqai07rd5kc0apllyz2dcngp7b005vln0vqlxq16825qcc61ka', 'https://archive.ubuntu.com/ubuntu/pool/main/a/alsa-lib/libasound2t64_1.2.11-1ubuntu0.6_amd64.deb'),
  ('libatk-bridge2.0-dev', '02ymfkl5grzy86h2v8fsazdynf219a4gy7zrv8d5wmvac61a2iqj', 'https://archive.ubuntu.com/ubuntu/pool/main/a/at-spi2-core/libatk-bridge2.0-dev_2.52.0-1build1_amd64.deb'),
  ('libatk1.0-dev', '08pj5rddylq11jpkm6znpn0sqygy5qbwjf7c5jcp8a12kcfzy4zf', 'https://archive.ubuntu.com/ubuntu/pool/main/a/at-spi2-core/libatk1.0-dev_2.52.0-1build1_amd64.deb'),
  ('libatspi2.0-dev', '06zl3bhwc24zm5hpzympk8n79rdgzshsjl40vh8dnqw7py0iqyrs', 'https://archive.ubuntu.com/ubuntu/pool/main/a/at-spi2-core/libatspi2.0-dev_2.52.0-1build1_amd64.deb'),
  ('libblkid-dev', '0djqx72hnf8hdxk3148i282rlmaq79ffm12bkb8sb77qcyprnk1g', 'https://archive.ubuntu.com/ubuntu/pool/main/u/util-linux/libblkid-dev_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libbrotli-dev', '0w7imfw58qcdyzipbk6ha8f07j6mf3kwjh24gq0070hvl95szd7f', 'https://archive.ubuntu.com/ubuntu/pool/main/b/brotli/libbrotli-dev_1.1.0-2ubuntu0.1_amd64.deb'),
  ('libcairo2-dev', '0g5vwlcf4x3nj7wf9ks95zq0vrp940a5z7sxcq5d6mx5f6rcrl05', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cairo/libcairo2-dev_1.18.0-3build1_amd64.deb'),
  ('libdatrie-dev', '1n6kss31qlwx8chgw22ghjhb5f6wszp4aiacpj6h169sz2gibrvl', 'https://archive.ubuntu.com/ubuntu/pool/main/libd/libdatrie/libdatrie-dev_0.2.13-3build1_amd64.deb'),
  ('libegl-dev', '144r4mwrdr5vdgqbysdcc8zglbwc2vq9qs3zpr5zrmmhdchia0rs', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libegl-dev_1.7.0-1build1_amd64.deb'),
  ('libegl1', '0msfk8gr7d1jwv6n7idp5qp5cym983xjjrr13hxvvxqnc9vzfjg5', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libegl1_1.7.0-1build1_amd64.deb'),
  ('libepoxy-dev', '0mvrzqv3dsc9bs7vxkfd5dfvnz5k08mq5215qggsnw6vsxvl6qf8', 'https://archive.ubuntu.com/ubuntu/pool/main/libe/libepoxy/libepoxy-dev_1.5.10-1build1_amd64.deb'),
  ('libexpat1-dev', '0j6srb5qmmgnnff9g688rw28wskx5fb2hq5c4sqxp81hq068ywmc', 'https://archive.ubuntu.com/ubuntu/pool/main/e/expat/libexpat1-dev_2.6.1-2ubuntu0.9_amd64.deb'),
  ('libffi-dev', '17b1r0lml7c4q2mni50kyqdwh2hm8pxifs824mij0xrviadra2bh', 'https://archive.ubuntu.com/ubuntu/pool/main/libf/libffi/libffi-dev_3.4.6-1build1_amd64.deb'),
  ('libfontconfig-dev', '01czgy8yn72rp8kr55nj8nqz3ln2j3s4y4663msvrn1rgc1z6j3r', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fontconfig/libfontconfig-dev_2.15.0-1.1ubuntu2_amd64.deb'),
  ('libfreetype-dev', '0a1sf7h0v5d1kiva18ivfpq18awiifvf5ks0ps3j661vsc4j2lfx', 'https://archive.ubuntu.com/ubuntu/pool/main/f/freetype/libfreetype-dev_2.13.2+dfsg-1ubuntu0.2_amd64.deb'),
  ('libfribidi-dev', '1wzlsmq498998ri4l0l5wqcy7gkqxjs6sipd87a8cvgm6zvybly6', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fribidi/libfribidi-dev_1.0.13-3build1_amd64.deb'),
  ('libgdk-pixbuf-2.0-dev', '18mhnn8awvdgr55f6bhblqkr2m6g5zb7flvznas06fzlw13qaayb', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gdk-pixbuf/libgdk-pixbuf-2.0-dev_2.42.10+dfsg-3ubuntu3.4_amd64.deb'),
  ('libgl-dev', '0l4jpmingl902rcarpgvwqdxjnr3nglymlinnif0vqmbz3c5y55p', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libgl-dev_1.7.0-1build1_amd64.deb'),
  ('libgl1', '029aa16rva2jc7lp71159m8rf8vhyrs7h7ddcssp7w43p3ggmcp2', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libgl1_1.7.0-1build1_amd64.deb'),
  ('libgl1-mesa-dev', '0x407bibm8ckalxnixpi565zhb7n233m7wp1h82r6dlafzxnj46x', 'https://archive.ubuntu.com/ubuntu/pool/main/m/mesa/libgl1-mesa-dev_25.2.8-0ubuntu0.24.04.5_amd64.deb'),
  ('libglib2.0-dev', '052hl5gyzy8y5kn1ackm2sdys1pgp22d01fyq01nc9cjh7b8h7bd', 'https://archive.ubuntu.com/ubuntu/pool/main/g/glib2.0/libglib2.0-dev_2.80.0-6ubuntu3.10_amd64.deb'),
  ('libglu1-mesa', '1na8s2g5s67bvrg31jc8h8wzdxz157s5k0g9386v1xpvxcz87222', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglu/libglu1-mesa_9.0.2-1.1build1_amd64.deb'),
  ('libglu1-mesa-dev', '15m3684nryj11fz3503jfazwg99jyyscmxm3l2dmwr09drpb1p6i', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglu/libglu1-mesa-dev_9.0.2-1.1build1_amd64.deb'),
  ('libglvnd-dev', '0gp7j2kilrm8n933awgf842n96ilrbmcphkhmjq32yna1fkqibhs', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libglvnd-dev_1.7.0-1build1_amd64.deb'),
  ('libglvnd0', '10jy7ljxhs6pizz0zlq4q7baqlnswvwy0sh88kxjng7pfiyf1x9k', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libglvnd0_1.7.0-1build1_amd64.deb'),
  ('libglx-dev', '15xpdqdmwsgwc5br9p8gihmn22rfvl55kbx382v207481aam89hf', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libglx-dev_1.7.0-1build1_amd64.deb'),
  ('libglx0', '15c7dlwvv9wnc5lbhsap69xmasr8sy1jw1svrf8dxarh5wc56jda', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libglx0_1.7.0-1build1_amd64.deb'),
  ('libgraphite2-dev', '0yiz0aj6wlq51gbbwlysjssfzyjr01dsg9lljwcalx2hd914rl0p', 'https://archive.ubuntu.com/ubuntu/pool/main/g/graphite2/libgraphite2-dev_1.3.14-2ubuntu0.24.04.1_amd64.deb'),
  ('libgtk-3-dev', '1bpxn7apygvynwx1cxv7vp5f1sw19w4c8bgl2xgfrfixidgbbprl', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk+3.0/libgtk-3-dev_3.24.41-4ubuntu1.3_amd64.deb'),
  ('libharfbuzz-dev', '06pspsv96kqck1dp5hm5dhm753gr4v7zibpxn0yjsa746iy15dh1', 'https://archive.ubuntu.com/ubuntu/pool/main/h/harfbuzz/libharfbuzz-dev_8.3.0-2ubuntu0.1_amd64.deb'),
  ('libjpeg-dev', '1d3jpsxkqdj1n66ciypngq877pnpb5y6kmnyxgyjywd1s5fwd9xa', 'https://archive.ubuntu.com/ubuntu/pool/main/libj/libjpeg8-empty/libjpeg-dev_8c-2ubuntu11_amd64.deb'),
  ('libjpeg-turbo8-dev', '0gcnkazgaqc1n54shm7z8d4997ncyislji4y39gmqdlz394fr6l3', 'https://archive.ubuntu.com/ubuntu/pool/main/libj/libjpeg-turbo/libjpeg-turbo8-dev_2.1.5-2ubuntu2_amd64.deb'),
  ('libmount-dev', '0dvazklcbwikd2v12ys0s1j0z171calkcnvsjq7nv97qvnqngh1a', 'https://archive.ubuntu.com/ubuntu/pool/main/u/util-linux/libmount-dev_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libogg-dev', '1p8f8h62332r1ig08ysbhmszql2jszhvx3662ppx6x4sqsi7zxxw', 'https://archive.ubuntu.com/ubuntu/pool/main/libo/libogg/libogg-dev_1.3.5-3build1_amd64.deb'),
  ('libogg0', '1h9azq3grkndrsz3zyb26khr8plb06sdwb9cgzqc60pvpbnjznzv', 'https://archive.ubuntu.com/ubuntu/pool/main/libo/libogg/libogg0_1.3.5-3build1_amd64.deb'),
  ('libopengl-dev', '0wy26w300a48xdn16qj81v9d1xhzniqayqbz7mf1wfc09s0f4l6s', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libopengl-dev_1.7.0-1build1_amd64.deb'),
  ('libopengl0', '0rir7yzr517p3qs515xxllvgy2fk176752zsjyv40fy1616vsdns', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libopengl0_1.7.0-1build1_amd64.deb'),
  ('libpango1.0-dev', '1w1qi242b7axwdiacjnjs40l8nqw893g9bd39xwrfj8ncdpk3j64', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/libpango1.0-dev_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpcre2-dev', '089xdwr1f2b2s6nr118disa52fk67hi87965nkzlj6xy7zz189sp', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pcre2/libpcre2-dev_10.42-4ubuntu2.2_amd64.deb'),
  ('libpixman-1-dev', '1s4lvjjsvxc23qss95ylbk6v1410vfjmppw0by5rz9nz02kxrs72', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pixman/libpixman-1-dev_0.42.2-1build1_amd64.deb'),
  ('libpng-dev', '0qr2h4934pkxl2d3lkr7jvsi16s0sidzf2fh4hahdq2a0p04n3fv', 'https://archive.ubuntu.com/ubuntu/pool/main/libp/libpng1.6/libpng-dev_1.6.43-5ubuntu0.7_amd64.deb'),
  ('libselinux1-dev', '0s1zmgb45vcds8d9a2zmfvnqvkmaq82qdg1lkhgs2j8z4nwprhrc', 'https://archive.ubuntu.com/ubuntu/pool/main/libs/libselinux/libselinux1-dev_3.5-2ubuntu2.1_amd64.deb'),
  ('libthai-dev', '0pghi85innpxzkiqkxf8pfziz3vnr5h6fblfg7fpnpyynq7qr6ld', 'https://archive.ubuntu.com/ubuntu/pool/main/libt/libthai/libthai-dev_0.1.29-2build1_amd64.deb'),
  ('libvorbis-dev', '1a3yiippghbagd267j2n940jvwwi9772fwc03vb5y99d2vcnp4dc', 'https://archive.ubuntu.com/ubuntu/pool/main/libv/libvorbis/libvorbis-dev_1.3.7-1build3_amd64.deb'),
  ('libvorbis0a', '0kb2lc6w071grl6m3cwq7c17769w6g46zj1d5xx7kafpbl5aq16p', 'https://archive.ubuntu.com/ubuntu/pool/main/libv/libvorbis/libvorbis0a_1.3.7-1build3_amd64.deb'),
  ('libvorbisenc2', '1m2mxg9cxh827whgjr3nii68y4ydydi4w3w2ijj30i0xx0gmcv46', 'https://archive.ubuntu.com/ubuntu/pool/main/libv/libvorbis/libvorbisenc2_1.3.7-1build3_amd64.deb'),
  ('libvorbisfile3', '05lklzjsk6lnmspjylz40bdk1vavac5k1rw6h7vxzzdv2hlca4ps', 'https://archive.ubuntu.com/ubuntu/pool/main/libv/libvorbis/libvorbisfile3_1.3.7-1build3_amd64.deb'),
  ('libwayland-dev', '1gky0iapzl0ss6x5r5z4f7yryglrxi9lya9yiphcfr6k2zqdh0vy', 'https://archive.ubuntu.com/ubuntu/pool/main/w/wayland/libwayland-dev_1.22.0-2.1build1_amd64.deb'),
  ('libx11-dev', '1qd8x3yzs55gbc55hip3sdixlhmxwvi2alv1z2dsal9azkd2hzj6', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libx11/libx11-dev_1.8.7-1ubuntu0.1_amd64.deb'),
  ('libxau-dev', '0l0fzi4sn4wkpnpscppw7kqrcwy0v8hsmpsm9lwhcz6qy9m3qy26', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxau/libxau-dev_1.0.9-1build6_amd64.deb'),
  ('libxcb-render0-dev', '1k4mm7rwca9rbyas55pksnrznv0kdprw3xw820xwsrk39axbrvkk', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb-render0-dev_1.15-1ubuntu2_amd64.deb'),
  ('libxcb-shm0-dev', '08sc40hzx85c3s29zp0cq0l35qvhfjv1dw4808c55hmiw9ap0hg1', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb-shm0-dev_1.15-1ubuntu2_amd64.deb'),
  ('libxcb1-dev', '0a4wvgm7jgh2fc66pvy4dwgyxcyz4jjiswjqz1brxz7a5x1y7bqv', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb1-dev_1.15-1ubuntu2_amd64.deb'),
  ('libxcomposite-dev', '1ybckjhhck5svp3gvxf1wf8qyskvm9wfq55rydwl7xyl10xrs52x', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcomposite/libxcomposite-dev_0.4.5-1build3_amd64.deb'),
  ('libxcursor-dev', '03i4irg63bapdgjyf91if844zvf0pi21v20jlvalvir363p2367l', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcursor/libxcursor-dev_1.2.1-1build1_amd64.deb'),
  ('libxdamage-dev', '02p2iqsrq0x8cmi134n13jm8d37k62h58qa9cxpd9394lz57l1k3', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxdamage/libxdamage-dev_1.1.6-1build1_amd64.deb'),
  ('libxdmcp-dev', '0rq6s34rbjli0n3zfmh522ryc6qq916y1mlrygsr5hlincq24bxs', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxdmcp/libxdmcp-dev_1.1.3-0ubuntu6_amd64.deb'),
  ('libxext-dev', '1wnwji689xrd6542f0nx0s7kzpc92azcnffgx3pbi3129xrbdgdm', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxext/libxext-dev_1.3.4-1build2_amd64.deb'),
  ('libxfixes-dev', '16s7bizygnclkaz3sv7rbfw13hhhj5w3pxiq4z0hzvv6fm9275q6', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxfixes/libxfixes-dev_6.0.0-2build1_amd64.deb'),
  ('libxi-dev', '0zkl6i8ymhbxrqy103hfzi334zd32kpmjkzd1130n4cimkrbiwj3', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxi/libxi-dev_1.8.1-1ubuntu0.2_amd64.deb'),
  ('libxinerama-dev', '1cq44cygdjm5zhr2i89768gxi6hcb7gs73scyq25lmww1yjkz9qk', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxinerama/libxinerama-dev_1.1.4-3build1_amd64.deb'),
  ('libxkbcommon-dev', '0nf37fsxaw35vlwgjy5143qvzkwpngkpxwiv7lq1diddzcgbdcp0', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxkbcommon/libxkbcommon-dev_1.6.0-1build1_amd64.deb'),
  ('libxrandr-dev', '0vzc15vkqbrh0v93jzsi5dg89nlnw2nf9sr96l83cbq5m6byc3lc', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxrandr/libxrandr-dev_1.5.2-2build1_amd64.deb'),
  ('libxrender-dev', '00h7inzz7j54a8dgfxrd95n8xhw3cw8nj9zvxl9dnww8jpgk51jp', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxrender/libxrender-dev_0.9.10-1.1ubuntu0.1_amd64.deb'),
  ('libxxf86vm-dev', '1bzi21cj9lzzc7jb8d1sgccfsz19qzc6pbpvm0k2b2ljyq178n4q', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxxf86vm/libxxf86vm-dev_1.1.4-1build4_amd64.deb'),
  ('libxxf86vm1', '1nm82r0r6k977mlwnjcqbdilaraklszv3p4ipk90ardqaagpkcj8', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxxf86vm/libxxf86vm1_1.1.4-1build4_amd64.deb'),
  ('x11proto-dev', '1kp7j0f2fmikykl7dgwynnggfqsq9q0kd2a39l0x9v3rzcpkmw9v', 'https://archive.ubuntu.com/ubuntu/pool/main/x/xorgproto/x11proto-dev_2023.2-1_all.deb'),
  ('zlib1g', '1yfxzda1g3ll69s2p9p3k4ig1f4crhc2695v3li6i58kvv44jqip', 'https://archive.ubuntu.com/ubuntu/pool/main/z/zlib/zlib1g_1.3.dfsg-3.1ubuntu2.3_amd64.deb'),
  ('zlib1g-dev', '0a4aivaxrz2nh245j3vr52c52ff8v7733pvcb4j8y1z196k056a1', 'https://archive.ubuntu.com/ubuntu/pool/main/z/zlib/zlib1g-dev_1.3.dfsg-3.1ubuntu2.3_amd64.deb'),
)

nix_amoeba_deps = package(
  name='amoeba-deps',
  version='1.1',
  sources=tuple(
    origin(name=name, sha256=sha256, url=url)
    for name, sha256, url in _SOURCES
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_almanah_runtime,),
  impure_host_toolchain=True,
  synopsis='Development headers and runtime libraries for building amoeba',
  home_page='https://www.ubuntu.com/',
  license='LGPL-2.1-or-later',
)
