# Manual SODS package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# Nixpkgs builds almanah from source with a 1175-package GTK,
# Evolution, GStreamer and toolchain closure.  Ubuntu ships the same
# 0.12.4 upstream release as a prebuilt amd64 package, so bundle its
# runtime libraries from the Ubuntu archive as a SODS dependency and
# install the compiled application around them.

_RUNTIME_INSTALL = Shell(
  Text(
    r'''set -eu
mkdir -p "$out/lib" "$out/share/glib-2.0/schemas" "$out/share/mime" \
  "$out/share/icons"
while IFS='=' read -r name path; do
  [ -n "$name" ] || continue
  unpacked="$TMPDIR/$name-unpacked"
  mkdir -p "$unpacked"
  dpkg-deb -x "$path" "$unpacked"
  if [ -d "$unpacked/usr/lib/x86_64-linux-gnu" ]; then
    cp -a "$unpacked/usr/lib/x86_64-linux-gnu/." "$out/lib/"
  fi
  for directory in glib-2.0 mime icons; do
    if [ -d "$unpacked/usr/share/$directory" ]; then
      cp -a "$unpacked/usr/share/$directory/." "$out/share/$directory/"
    fi
  done
done <<EOF
${SODS_SOURCES:-}
EOF
chmod -R u+w "$out"
if command -v glib-compile-schemas >/dev/null 2>&1; then
  glib-compile-schemas "$out/share/glib-2.0/schemas" 2>/dev/null || true
fi
if [ -x "$out/lib/gdk-pixbuf-2.0/gdk-pixbuf-query-loaders" ]; then
  GDK_PIXBUF_MODULEDIR="$out/lib/gdk-pixbuf-2.0/2.10.0/loaders" \
    "$out/lib/gdk-pixbuf-2.0/gdk-pixbuf-query-loaders" \
    > "$out/lib/gdk-pixbuf-2.0/2.10.0/loaders.cache" 2>/dev/null || true
fi'''
  )
)

_INSTALL = Shell(
  Text(
    r'''set -eu
unpacked="$TMPDIR/almanah-unpacked"
mkdir -p "$unpacked" "$out/bin" "$out/libexec/almanah" "$out/share"
dpkg-deb -x "$src" "$unpacked"
cp -a "$unpacked/usr/bin/almanah" "$out/libexec/almanah/almanah"
cp -a "$unpacked/usr/share/." "$out/share/"
runtime=
while IFS='=' read -r name path; do
  if [ "$name" = almanah-runtime ]; then runtime=$path; fi
done <<EOF
${SODS_INPUTS:-}
EOF
if [ -z "$runtime" ]; then
  echo 'almanah: missing almanah-runtime input' >&2
  exit 1
fi
chmod -R u+w "$out"
mkdir -p "$out/share/glib-2.0/schemas"
if [ -d "$runtime/share/glib-2.0/schemas" ]; then
  cp -a "$runtime/share/glib-2.0/schemas/." "$out/share/glib-2.0/schemas/"
fi
if command -v glib-compile-schemas >/dev/null 2>&1; then
  glib-compile-schemas "$out/share/glib-2.0/schemas" 2>/dev/null || true
fi
{
  printf '%s\n' '#!/bin/sh'
  printf 'export LD_LIBRARY_PATH="%s/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n' "$runtime"
  printf 'export XDG_DATA_DIRS="%s/share${XDG_DATA_DIRS:+:$XDG_DATA_DIRS}"\n' "$out"
  printf 'export GSETTINGS_SCHEMA_DIR="%s/share/glib-2.0/schemas${GSETTINGS_SCHEMA_DIR:+:$GSETTINGS_SCHEMA_DIR}"\n' "$out"
  printf 'export GDK_PIXBUF_MODULE_FILE="%s/lib/gdk-pixbuf-2.0/2.10.0/loaders.cache"\n' "$runtime"
  printf 'export GIO_EXTRA_MODULES="%s/lib/gio/modules"\n' "$runtime"
  printf '%s\n' 'exec "$(dirname "$0")/../libexec/almanah/almanah" "$@"'
} > "$out/bin/almanah"
chmod 755 "$out/bin/almanah"'''
  )
)

_RUNTIME_SOURCES = (
  ('libaspell15', '13wsr6il87xgl60wpyyi4y66xm6g4h5r3ckcnv9913c9cz2vcq9l',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/aspell/'
    + 'libaspell15_0.60.8.1-1build1_amd64.deb'),
  ('libassuan0', '1wns245lcqr1nvp7r40wblgpj9lcq6p3ndrp3wc5vyzzlrmfxijr',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/liba/libassuan/'
    + 'libassuan0_2.5.6-1build1_amd64.deb'),
  ('libatk-bridge2.0-0t64', '16wch2g9p66023kgn84jvs2i0xr03ffk1z9winkm6y8g7izd9dr2',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/at-spi2-core/'
    + 'libatk-bridge2.0-0t64_2.52.0-1build1_amd64.deb'),
  ('libatk1.0-0t64', '1yd4hkf14pz60f9ba25zaxnqpswiyr26i1jb7hn7rwal16qd9ia2',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/at-spi2-core/'
    + 'libatk1.0-0t64_2.52.0-1build1_amd64.deb'),
  ('libatspi2.0-0t64', '1mx187ilqbcjb044r281cy26rias58wnkpp8dhnrrjhf13jar1nn',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/at-spi2-core/'
    + 'libatspi2.0-0t64_2.52.0-1build1_amd64.deb'),
  ('libavahi-client3', '1k21q99900fdg237fza4na793i3ara3h2qpj7473arbbnp89n8k4',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/avahi/'
    + 'libavahi-client3_0.8-13ubuntu6.3_amd64.deb'),
  ('libavahi-common-data', '07rm29j0swgllzg7mvkmfbc1i2xdy1c51zhh2chgalim8yb9k48y',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/avahi/'
    + 'libavahi-common-data_0.8-13ubuntu6.3_amd64.deb'),
  ('libavahi-common3', '0gdrpbdhrv962i961df09d978v0v4s88idm09ngxyym0bdsq1lcs',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/a/avahi/'
    + 'libavahi-common3_0.8-13ubuntu6.3_amd64.deb'),
  ('libblkid1', '0qh5ymfbk5q6sml7367d781v2zr54cjkdy4rs9a7an5by0cifp7w',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/u/util-linux/'
    + 'libblkid1_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libbrotli1', '1pk1miqjp59k2npr2rpdvlvm1v9qsqjhxcxa21shvww1dnl8icbh',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/b/brotli/'
    + 'libbrotli1_1.1.0-2ubuntu0.1_amd64.deb'),
  ('libbsd0', '0vy8wr4hjaxnq9dhs1z4459qvs2b3pxnrgz9cd1gsp5ccc47p1gk',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libb/libbsd/'
    + 'libbsd0_0.12.1-1build1.1_amd64.deb'),
  ('libbz2-1.0', '0shj91ndh04473ivv419wfscjwrdgldqh0nf5y5h3r8y1fq0ivin',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/b/bzip2/'
    + 'libbz2-1.0_1.0.8-5.1ubuntu0.1_amd64.deb'),
  ('libcairo-gobject2', '00y4x1r8z10r4xbbl0i9vc11qwqapmkf3w57rglwjps58fz3qj7m',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/c/cairo/'
    + 'libcairo-gobject2_1.18.0-3build1_amd64.deb'),
  ('libcairo2', '0dmvdc7mydyf2hi77zj3ysn2vrsn7c57p4xv9116xzw9d0q0p5cn',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/c/cairo/'
    + 'libcairo2_1.18.0-3build1_amd64.deb'),
  ('libcamel-1.2-64t64', '08bi36s22f3j3yzf4dn561g8bqwildn91kclvpqpwvcg0pq5g7b2',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/evolution-data-server/'
    + 'libcamel-1.2-64t64_3.52.3-0ubuntu1.2_amd64.deb'),
  ('libcap2', '0sidvvznpp6m51afrq4q71adqij99wj2z1b2irjjlmb6gk3jgii3',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libc/libcap2/'
    + 'libcap2_2.66-5ubuntu2.4_amd64.deb'),
  ('libcolord2', '0m9kiqk1i1jsq5s9ip50g8q5jpj59rcicd8k58q0cran5nr8w57g',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/c/colord/'
    + 'libcolord2_1.4.7-1build2_amd64.deb'),
  ('libcom-err2', '1jdv0xkzxf9cla5nw3cmddmxhgh77zjdc6kpizdqdgysawq4vcks',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/e2fsprogs/'
    + 'libcom-err2_1.47.0-2.4~exp1ubuntu4.1_amd64.deb'),
  ('libcryptui0a', '0k7bbf7cxbzwfkkgv402fr8gn5ljjswaw46rwqafk9lr6qz8x452',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/universe/libc/libcryptui/'
    + 'libcryptui0a_3.12.2-8build1_amd64.deb'),
  ('libcups2t64', '1hf8rdzmk7dpdfs5flj57h2z6lisni07mmypypqxca7xh6drj54n',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/c/cups/'
    + 'libcups2t64_2.4.7-1.2ubuntu7.17_amd64.deb'),
  ('libdatrie1', '0izl4y3jaagsf5nhgnca4w1pl7srz5p1rkiqpm7sqgj11vj69q8s',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libd/libdatrie/'
    + 'libdatrie1_0.2.13-3build1_amd64.deb'),
  ('libdb5.3t64', '07hn2d50x0vhg2j2lwsp3sz7jmb8snjpsabbpjvx1zfqzb42b2m7',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/d/db5.3/'
    + 'libdb5.3t64_5.3.28+dfsg2-7_amd64.deb'),
  ('libdbus-1-3', '167869np6k0x325w9dg7av34v1qmr8j8wpazsg0l4r2gvqmbshjm',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/d/dbus/'
    + 'libdbus-1-3_1.14.10-4ubuntu4.2_amd64.deb'),
  ('libdbus-glib-1-2', '0zh79q8fnvamnyf7idwfdq1wwh9dw0qmdq84vnx4q7nhsz7wp90z',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/d/dbus-glib/'
    + 'libdbus-glib-1-2_0.112-3build2_amd64.deb'),
  ('libdeflate0', '0scjcdl0xzjrqzxq17hnvq3yl3g3na5s8kdqf600bdd9cfgglzcf',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libd/libdeflate/'
    + 'libdeflate0_1.19-1build1.1_amd64.deb'),
  ('libecal-2.0-3', '067yc7c68cvsyp6idzyf76bq28vgydai8dmfixdy17l62wskxjs6',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/evolution-data-server/'
    + 'libecal-2.0-3_3.52.3-0ubuntu1.2_amd64.deb'),
  ('libedataserver-1.2-27t64', '1wvbqy97ky7kjsd8dgpiljigd2931gs6axay48m04q59mhzjy85f',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/evolution-data-server/'
    + 'libedataserver-1.2-27t64_3.52.3-0ubuntu1.2_amd64.deb'),
  ('libenchant-2-2', '09kly7761zq88y2x5dwp0xks579d0wydi91ykdj01zspxrfcpbjg',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/enchant-2/'
    + 'libenchant-2-2_2.3.3-2build2_amd64.deb'),
  ('libepoxy0', '07wzsckrcllyh0wpg8wgd2d8bcg9xfskq2bb8whr1f3z9vd59rz2',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libe/libepoxy/'
    + 'libepoxy0_1.5.10-1build1_amd64.deb'),
  ('libexpat1', '1hi4wb5dxhqbgnnwrsyziwym2y05wffa53c8dhbzfm96yvak9q50',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/e/expat/'
    + 'libexpat1_2.6.1-2ubuntu0.9_amd64.deb'),
  ('libffi8', '18iqy2svv1yaqv8skpj3903ajvjfsb8fzx2138rws26y8ivnlzk3',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libf/libffi/'
    + 'libffi8_3.4.6-1build1_amd64.deb'),
  ('libfontconfig1', '11nmv39w99fv5fmgay53nz2c7gjyva7gjdjh522dn7q2xz7hbg52',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/f/fontconfig/'
    + 'libfontconfig1_2.15.0-1.1ubuntu2_amd64.deb'),
  ('libfreetype6', '19l8vh5a95wzjfq93azfh9qamv7zyc26zmdj90pzm5v1ban3nvcc',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/f/freetype/'
    + 'libfreetype6_2.13.2+dfsg-1ubuntu0.2_amd64.deb'),
  ('libfribidi0', '07fx8vrkls796fhn2wg7j0js1riqhlkccci6xspxzq4wsdch5mbc',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/f/fribidi/'
    + 'libfribidi0_1.0.13-3build1_amd64.deb'),
  ('libgck-2-2', '0fbnvr86rdr42l06b9ypn6mp06alcx2rd7v3jzxhz5pmpfkck61m',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gcr4/libgck-2-2_4.2.0-5_amd64.deb'),
  ('libgcr-4-4', '01sir1jgxj884j5qkvwd3a09xmaj38pg05l3f3gnjhki6fx9xqm4',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gcr4/libgcr-4-4_4.2.0-5_amd64.deb'),
  ('libgcrypt20', '02qacnp9gj6w13x052hxg3k9fchxlf5bnvfpspaz5xiwm3m9wywm',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libg/libgcrypt20/'
    + 'libgcrypt20_1.10.3-2ubuntu0.2_amd64.deb'),
  ('libgdk-pixbuf-2.0-0', '0sd532h0kk8q99yr1x4czcpljbl33r3fc0dgx8wyjbafgwbbaarc',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gdk-pixbuf/'
    + 'libgdk-pixbuf-2.0-0_2.42.10+dfsg-3ubuntu3.4_amd64.deb'),
  ('libgdk-pixbuf2.0-common', '1bf1px2dvqlpr0pimbxvcgs7r8mz0y8gr31h9m4a7knp79kz8syh',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gdk-pixbuf/'
    + 'libgdk-pixbuf2.0-common_2.42.10+dfsg-3ubuntu3.4_all.deb'),
  ('libglib2.0-0t64', '1wqd34bgfqdbjm7kxlkdgcjwfqxk0axydfpx0bidydjvcl7na6zz',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/glib2.0/'
    + 'libglib2.0-0t64_2.80.0-6ubuntu3.10_amd64.deb'),
  ('libgmp10', '03dfycimkhpldld7fd0bikqmplvs8z9xiaapycrip3psbm88lpr8',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gmp/'
    + 'libgmp10_6.3.0+dfsg-2ubuntu6.1_amd64.deb'),
  ('libgnutls30t64', '1qljnq8wj98vddkn61yzljkmm40zjdgp86f0zavscphc4rb4g55q',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gnutls28/'
    + 'libgnutls30t64_3.8.3-1.1ubuntu3.6_amd64.deb'),
  ('libgpg-error0', '1vvs016vbpm2p23l25ndpsyblz6nfg31vi957wva0wqa33l4wrck',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libg/libgpg-error/'
    + 'libgpg-error0_1.47-3build2.1_amd64.deb'),
  ('libgpgme11t64', '0n6l1pz4g61gjj3bhrxs9gnpmi6bjcq77928fmabvjz23xy5qbii',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gpgme1.0/'
    + 'libgpgme11t64_1.18.0-4.1ubuntu4.1_amd64.deb'),
  ('libgraphite2-3', '1jqlx6xx3w4pnc7f4y4w9cgk9yk93mam1xf2ww763mkhcq7yl4r4',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/graphite2/'
    + 'libgraphite2-3_1.3.14-2ubuntu0.24.04.1_amd64.deb'),
  ('libgssapi-krb5-2', '02yp7cfyk892q284q8n748pfh3qid3z5sdv3lwv39k4nxr0qkcsv',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/k/krb5/'
    + 'libgssapi-krb5-2_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libgtk-3-0t64', '1z36a7nw56dc2hsbz1gi7bc0bdpw1rnj36072r1x44jb4c4f6qgx',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gtk+3.0/'
    + 'libgtk-3-0t64_3.24.41-4ubuntu1.3_amd64.deb'),
  ('libgtk-3-common', '0l3rar0ydagssx4amavbdj3bwqb7j5hjw0fy16igc50ywmmf2fqr',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/g/gtk+3.0/'
    + 'libgtk-3-common_3.24.41-4ubuntu1.3_all.deb'),
  ('libgtksourceview-4-0', '0xlc3lwlz7dmbvjlfnli3k75gskg9wcjyv1rkkjhrh6f750sj64s',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/universe/g/gtksourceview4/'
    + 'libgtksourceview-4-0_4.8.4-5build4_amd64.deb'),
  ('libgtksourceview-4-common', '091gbd8f3alaq0nnzzxwhsx3xp1jllb62j4w6zvwdqrj1jzir568',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/universe/g/gtksourceview4/'
    + 'libgtksourceview-4-common_4.8.4-5build4_all.deb'),
  ('libgtkspell3-3-0', '0jf28g84qd6ldk6wivgwhqy21nnydhb1lcc40nrqfj91w5gi6iyz',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/universe/g/gtkspell3/'
    + 'libgtkspell3-3-0_3.0.10-1build2_amd64.deb'),
  ('libharfbuzz0b', '1mbsszcgvf6qpq2b6jy6llz5jpqlnba8prp87my8ypln96wm0brm',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/h/harfbuzz/'
    + 'libharfbuzz0b_8.3.0-2ubuntu0.1_amd64.deb'),
  ('libhogweed6t64', '16zln34ls8dpa3swp6b716vflvxwdw26fdck3h70dacvsklzgdd9',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/n/nettle/'
    + 'libhogweed6t64_3.9.1-2.2build1.1_amd64.deb'),
  ('libhunspell-1.7-0', '08ns2cm9784s4py8aap5882n3xkqjp6244gpvk0icyj8xmlr113p',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/h/hunspell/'
    + 'libhunspell-1.7-0_1.7.2+really1.7.2-10build3_amd64.deb'),
  ('libical3t64', '1hj3h0958lnjfmnhyixlsyfqvgcaxfnzrzr449yqayinr0fypynz',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libi/libical3/'
    + 'libical3t64_3.0.17-1.1build3_amd64.deb'),
  ('libicu74', '1l28jp90mylwg5f7b82j533nm3502zm80jr4svnm5bfv0cmznzwg',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/i/icu/'
    + 'libicu74_74.2-1ubuntu3.3_amd64.deb'),
  ('libidn2-0', '1lvppqa8rrrs8b89nx178v8s5ja7lm3xw5c1ymjkp8lmy06x3gs6',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libi/libidn2/'
    + 'libidn2-0_2.3.7-2build1.1_amd64.deb'),
  ('libjbig0', '0nhpijvr03a8ijl2c1h7mx2wz188r6a67xb0mn314fi1hq57cjh7',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/j/jbigkit/'
    + 'libjbig0_2.1-6.1ubuntu2_amd64.deb'),
  ('libjpeg-turbo8', '1ch08nn2s5l3w4jm0sig09rmm2fz5izfsakxg3xqh5laphimp2zn',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libj/libjpeg-turbo/'
    + 'libjpeg-turbo8_2.1.5-2ubuntu2_amd64.deb'),
  ('libjpeg8', '1jdarvcv6l5l5ylpqfs247j9g96xl1l6v82qy4mgdp9bjy1dcvjd',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libj/libjpeg8-empty/'
    + 'libjpeg8_8c-2ubuntu11_amd64.deb'),
  ('libjson-glib-1.0-0', '12d0rg5iyan07sw3wxzqg83hqhr78nlxdw70scwdynkqj6yzn423',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/j/json-glib/'
    + 'libjson-glib-1.0-0_1.8.0-2build2_amd64.deb'),
  ('libjson-glib-1.0-common', '1b39anpr376gw1rys7h62qfdzybrwc57qqh40ck3x464k9l93k84',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/j/json-glib/'
    + 'libjson-glib-1.0-common_1.8.0-2build2_all.deb'),
  ('libk5crypto3', '0khgvfmbcrmrr1da4bmhrhr5a5rfca1fjph1l3ldll6vxx58vfra',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/k/krb5/'
    + 'libk5crypto3_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libkeyutils1', '12isd04xb0h3za7bq02ccrccf8rc0ar6z5fzdkj7k08jn2cg2y86',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/k/keyutils/'
    + 'libkeyutils1_1.6.3-3build1_amd64.deb'),
  ('libkrb5-3', '0f7z316z2sld4da1fll1c7zkffhnyqy04jl8h8qc5k6jd9f338yf',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/k/krb5/'
    + 'libkrb5-3_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libkrb5support0', '0nh0kyljyvm7ispmzm95nvhb5zrgiwmgmn27wi7hgccha4yganqy',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/k/krb5/'
    + 'libkrb5support0_1.20.1-6ubuntu2.13_amd64.deb'),
  ('liblcms2-2', '07d7mp6y251s9s3hfckg1mbrhhwgqkr7930m79rc8ddcap76i0zl',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/l/lcms2/'
    + 'liblcms2-2_2.14-2ubuntu0.1_amd64.deb'),
  ('liblerc4', '1ryhlnq26b41jzl3jbwnx6f58k9zbxzpbws4npv68rf553xdpfgi',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/l/lerc/'
    + 'liblerc4_4.0.0+ds-4ubuntu2_amd64.deb'),
  ('liblz4-1', '1bfb9r6sc2bjam5r5hh2qhml66xhsx0wjlgypxg2viaw1lkk34ri',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/l/lz4/'
    + 'liblz4-1_1.9.4-1build1.1_amd64.deb'),
  ('liblzma5', '0rr1wl5bv6nmx08410195xmlrib15kl33a227wfy4cck6fi5vksv',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/x/xz-utils/'
    + 'liblzma5_5.6.1+really5.4.5-1ubuntu0.4_amd64.deb'),
  ('libmd0', '1rqffa6hwb7dy6zxyz7rwzin4wc5ah2slngcaypnl98zqk9h3fp5',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libm/libmd/'
    + 'libmd0_1.1.0-2build1.1_amd64.deb'),
  ('libmount1', '0yzl1fcn6ib6mvys4nc1z8ncx1vlmf4qwmq758bnfha6qrsr6bds',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/u/util-linux/'
    + 'libmount1_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libnettle8t64', '0vs0ldy135b4qqqwd5xqrsxrfv306fscl77m10zhhcr6jz0zp5vd',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/n/nettle/'
    + 'libnettle8t64_3.9.1-2.2build1.1_amd64.deb'),
  ('libnghttp2-14', '1jfk67xdvy7s2530iq17l6cwmwg540wldkwhqahvaqh9pwrsvybd',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/n/nghttp2/'
    + 'libnghttp2-14_1.59.0-1ubuntu0.5_amd64.deb'),
  ('libnspr4', '1d077hla4nimd6q623c4h5dswnmicl8c6mm7yl9plv0z14nyfyg5',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/n/nspr/'
    + 'libnspr4_4.35-1.1build1_amd64.deb'),
  ('libnss3', '1fzif53msqgxhzad686c4xrfvpsk2abyv47xqgqd0s50166dy7z1',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/n/nss/libnss3_3.98-1ubuntu0.3_amd64.deb'),
  ('libp11-kit0', '1wkv8x7xjmmd8d93z620vipdbg13hqmsbyid97qzb2cxq7m8mig7',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/p11-kit/'
    + 'libp11-kit0_0.25.3-4ubuntu2.2_amd64.deb'),
  ('libpango-1.0-0', '03ff81zazk2g0w7lgp82ma2jhavi5vc3lm4jy62rx2x75h59jhlg',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/pango1.0/'
    + 'libpango-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpangocairo-1.0-0', '1mrqb5vib57d8ik896ya81zqp3yaf92v6z706wj87jlsl3g585rp',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/pango1.0/'
    + 'libpangocairo-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpangoft2-1.0-0', '19p9x0rln6byzcbf7bb7a0m0i9mj8q965pzqd28888ky8rlv0cb4',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/pango1.0/'
    + 'libpangoft2-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpcre2-8-0', '1slmcvjps84pp7ashfn9qcp57v685v3m09m9gq1np7cpgv5sf7gl',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/pcre2/'
    + 'libpcre2-8-0_10.42-4ubuntu2.2_amd64.deb'),
  ('libpixman-1-0', '089l47dp14iivz6kq79wh17bh266pw4axmcxmgp1aij29hf97hnr',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/p/pixman/'
    + 'libpixman-1-0_0.42.2-1build1_amd64.deb'),
  ('libpng16-16t64', '0v14gfd1l0mlww0p10h5kdgwbb7a0s7v3rlqpb720a4v12xnlgc6',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libp/libpng1.6/'
    + 'libpng16-16t64_1.6.43-5ubuntu0.7_amd64.deb'),
  ('libpsl5t64', '0fghck5apmsxv7gqmi33r76jfb7q8zqc8wwx42ivd45f0c9mvj56',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libp/libpsl/'
    + 'libpsl5t64_0.21.2-1.1build1_amd64.deb'),
  ('libsecret-1-0', '1k8yakk0d1m1ifqxlxlqajg8svl4791r777r50ih8crcr7zn6wkx',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libs/libsecret/'
    + 'libsecret-1-0_0.21.4-1build3_amd64.deb'),
  ('libsecret-common', '0nxvp3bacas564c8va7dygwijcn4avx8gs6blhjzslg44s86x1j1',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libs/libsecret/'
    + 'libsecret-common_0.21.4-1build3_all.deb'),
  ('libselinux1', '06cdk0bwdz91fscd4kv3wpfxl76yhh73wxaa9iv1gvs6dz1adfka',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libs/libselinux/'
    + 'libselinux1_3.5-2ubuntu2.1_amd64.deb'),
  ('libsharpyuv0', '149702ih2r6jd2i6ra9yy6rngz01hbiqiahk4cck97av9r4n65sf',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libw/libwebp/'
    + 'libsharpyuv0_1.3.2-0.4build3_amd64.deb'),
  ('libsoup-3.0-0', '112s243qwjchlgwd5jc33qhfvnvw1kphcyp4v6w3jrgpki7c0r4h',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libs/libsoup3/'
    + 'libsoup-3.0-0_3.4.4-5ubuntu0.11_amd64.deb'),
  ('libsoup-3.0-common', '13r7l7z6xrb4nw9x7jhxsy8gyp1sk9yvg6d2x2qxnqgv1gqxgab9',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libs/libsoup3/'
    + 'libsoup-3.0-common_3.4.4-5ubuntu0.11_all.deb'),
  ('libsqlite3-0', '194yxxdjgfcxbvrr4kypmz70dby5967iv35p8irz1rpd0imciy1p',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/s/sqlite3/'
    + 'libsqlite3-0_3.45.1-1ubuntu2.12_amd64.deb'),
  ('libssl3t64', '1fa941196dl6473s36d6v9bjq8gzlkvb07kqrv0kgd84d6443jf2',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/o/openssl/'
    + 'libssl3t64_3.0.13-0ubuntu3.18_amd64.deb'),
  ('libsystemd0', '07hnpznr8cfvrbdzqbq324h2z004aj08h8jcyg1ajrj30gbq669l',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/s/systemd/'
    + 'libsystemd0_255.4-1ubuntu8.19_amd64.deb'),
  ('libtasn1-6', '1rxx0jhxz361kvfz1h5qa0xay0h8pfkzqnys7d9fllpr8b8rlb7q',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libt/libtasn1-6/'
    + 'libtasn1-6_4.19.0-3ubuntu0.24.04.2_amd64.deb'),
  ('libthai-data', '1dzzkgrirp6cvp6xmlc4vf6kbii197v3nzzddf0rf2r92jkx8db0',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libt/libthai/'
    + 'libthai-data_0.1.29-2build1_all.deb'),
  ('libthai0', '022mmzk4m97l9q9ddj8xs3l70r5a00c1ajb49rvlnjpqqm2p1njs',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libt/libthai/'
    + 'libthai0_0.1.29-2build1_amd64.deb'),
  ('libtiff6', '1phaxycn68fbx8iaa3v8p4wffaij9an5s4dqgysrb0n08zwv1ryz',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/t/tiff/'
    + 'libtiff6_4.5.1+git230720-4ubuntu2.7_amd64.deb'),
  ('libudev1', '0q4jpf41r5dzzjn3lpmdrndx8w6yyczm0l0sp7bsbxkiilqdrfds',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/s/systemd/'
    + 'libudev1_255.4-1ubuntu8.19_amd64.deb'),
  ('libunistring5', '18v5p03qxa2mpa2k2yvqyv4q7vsnsn2bgjd9l7xk6ipmnmbpcg90',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libu/libunistring/'
    + 'libunistring5_1.1-2build1.1_amd64.deb'),
  ('libwayland-client0', '07c8hw1sk27v2cpzy1zg6lzgx3q5xc0qyips4bm9n53m3paaxw3a',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/w/wayland/'
    + 'libwayland-client0_1.22.0-2.1build1_amd64.deb'),
  ('libwayland-cursor0', '09ykf68q1qgfyslijabargs4216d25f66605ry2cjdwfgsi0vhi9',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/w/wayland/'
    + 'libwayland-cursor0_1.22.0-2.1build1_amd64.deb'),
  ('libwayland-egl1', '05ig7g7f6k2yiaiqhbzdm2fd7czfakcqz3qvanhf0a34fz91gkbn',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/w/wayland/'
    + 'libwayland-egl1_1.22.0-2.1build1_amd64.deb'),
  ('libwebp7', '11143karb1wm3d8mhnaqsqkr7cpk6516b54p37vk3idvy0wn8vy8',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libw/libwebp/'
    + 'libwebp7_1.3.2-0.4build3_amd64.deb'),
  ('libx11-6', '1cqqsj1q097j8vxbslgd8kv420vnm5y5i02ck5brl6h8fwsgf0li',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libx11/'
    + 'libx11-6_1.8.7-1ubuntu0.1_amd64.deb'),
  ('libx11-data', '02v3x7wncaw6lmpay7425lyn5vgakzjfwjgxwjxf0y3iirx0zdsw',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libx11/'
    + 'libx11-data_1.8.7-1ubuntu0.1_all.deb'),
  ('libxau6', '102w3k70hgr957hfbxx9a90hh1lh7pdf1szdrax968x6s7qjj3g4',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxau/'
    + 'libxau6_1.0.9-1build6_amd64.deb'),
  ('libxcb-render0', '1ibjq8amj002755jnjn5lknnpyvihdp215p4l9g3ns8sidka10vx',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxcb/'
    + 'libxcb-render0_1.15-1ubuntu2_amd64.deb'),
  ('libxcb-shm0', '0993vx6bwl6fwhznnr4s5n9j178xnvwx6f99q92bmwarsj015792',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxcb/'
    + 'libxcb-shm0_1.15-1ubuntu2_amd64.deb'),
  ('libxcb1', '0n7shyb4pvb6p4k38yli3p2i8fscqfpjiw0vdwr9hwxd24fn3ip1',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxcb/'
    + 'libxcb1_1.15-1ubuntu2_amd64.deb'),
  ('libxcomposite1', '027kq058df21ys949hn93xb6fwxq6ap0w244yaxqqy8bwyd5sbd1',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxcomposite/'
    + 'libxcomposite1_0.4.5-1build3_amd64.deb'),
  ('libxcursor1', '0kghx7v48rx0whlfq2hzi4yy89hic4rickig1pz44kj547kfwjqs',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxcursor/'
    + 'libxcursor1_1.2.1-1build1_amd64.deb'),
  ('libxdamage1', '1v9mdlv9vs63zw54j03m69knzj9x0jfbngpmiv9fp5p94przm4b8',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxdamage/'
    + 'libxdamage1_1.1.6-1build1_amd64.deb'),
  ('libxdmcp6', '1fs2xvlcxranq6c8yzhl4agm48mgh1lmxyfh6igs9qhww7y3dlxw',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxdmcp/'
    + 'libxdmcp6_1.1.3-0ubuntu6_amd64.deb'),
  ('libxext6', '0yan538q0bsx54nv9qsypk356k2qh44wdf1knyvxgsgcm5lkjy25',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxext/'
    + 'libxext6_1.3.4-1build2_amd64.deb'),
  ('libxfixes3', '0jjy8n993rhj1h3qbr75l74qlg2ibzs0pkf006g28qyhrif03q8f',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxfixes/'
    + 'libxfixes3_6.0.0-2build1_amd64.deb'),
  ('libxi6', '0jp5v9lq5j7c1magshbibywi79af83nsk6zvc754bacj0fg2282q',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxi/'
    + 'libxi6_1.8.1-1ubuntu0.2_amd64.deb'),
  ('libxinerama1', '0fgj37k60xl802g5pavbhaiy8linrbs8mx0vyhaf61mvzlz3mjf8',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxinerama/'
    + 'libxinerama1_1.1.4-3build1_amd64.deb'),
  ('libxkbcommon0', '0r6n49v62ykq3ifcnzj010ww4c665j3hpchwd8ll1dgg4fsax71b',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxkbcommon/'
    + 'libxkbcommon0_1.6.0-1build1_amd64.deb'),
  ('libxml2', '1l9aw6b8hnyk1d0929syx2qcxhviml6f8rg385bn0vqybkw6b865',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxml2/'
    + 'libxml2_2.9.14+dfsg-1.3ubuntu3.10_amd64.deb'),
  ('libxrandr2', '0v95sr0wsqdnlrf5w3aaawvcp4d13qixjhfjiasj8msgb5g5m5gj',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxrandr/'
    + 'libxrandr2_1.5.2-2build1_amd64.deb'),
  ('libxrender1', '0fdxapzal7mbjhc9hz9id8y8mqs49srdgbi2ar8pfp5w61zxmyvd',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libx/libxrender/'
    + 'libxrender1_0.9.10-1.1ubuntu0.1_amd64.deb'),
  ('libzstd1', '1nsb24yffxxsh1366fmc6w7l67wgbk2y5m620q36zrn7vx3fgzg1',
    'https://archive.ubuntu.com/ubuntu/'
    + 'pool/main/libz/libzstd/'
    + 'libzstd1_1.5.5+dfsg2-2ubuntu0.1_amd64.deb'),
)

nix_almanah_runtime = package(
  name='almanah-runtime',
  version='0.12.4',
  sources=tuple(
    origin(
      name=name,
      sha256=sha256,
      url=url,
    )
    for name, sha256, url in _RUNTIME_SOURCES
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_RUNTIME_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Ubuntu runtime libraries for Almanah',
  home_page='https://www.ubuntu.com/',
  license='LGPL-2.1-or-later',
)

nix_almanah = package(
  name='almanah',
  version='0.12.4',
  source=origin(
    name='almanah_0.12.4-2_amd64.deb',
    sha256='0z175azk3m01i1dwnq08pdgxzdq778cslba8llwk7k40ay3h0hd5',
    url=(
      'https://archive.ubuntu.com/ubuntu/pool/universe/a/almanah/'
      'almanah_0.12.4-2_amd64.deb'
    ),
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  inputs=(nix_almanah_runtime,),
  impure_host_toolchain=True,
  synopsis='Small GTK application to allow to keep a diary of your life',
  home_page='https://gitlab.gnome.org/GNOME/almanah',
  license='GPL-3.0-or-later',
)
