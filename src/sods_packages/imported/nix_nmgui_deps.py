# Manual SODS dependency package for the Nix triage target.
from __future__ import annotations

from sods.core.text import Text
from sods.pkgs.buildsystems import trivial_build_system
from sods.pkgs.origin import origin
from sods.pkgs.package import package
from sods.pkgs.phases import Phase, Phases, Shell

# nmgui is a small pure-Python GTK 4 application.  Building GTK 4, PyGObject
# and their closure from source is far larger than the package itself; Ubuntu
# 24.04 provides matching GTK 4 runtime libraries, GObject introspection data
# and Python modules, so bundle the needed .debs as one SODS dependency.
_INSTALL = Shell(
  Text(
    r'''set -eu
root="$TMPDIR/root"
mkdir -p "$root" "$out/lib" "$out/include" "$out/share" "$out/bin" "$out/libexec"
list="$TMPDIR/sources.list"
printf '%s\n' "${SODS_SOURCES:-}" > "$list"
xargs -P "${SODS_JOBS:-4}" -I{} sh -c 'path=${1#*=}; dpkg-deb -x "$path" "$2"' sh {} "$root" < "$list"
for directory in include share bin libexec; do
  if [ -d "$root/usr/$directory" ]; then
    cp -a "$root/usr/$directory/." "$out/$directory/"
  fi
done
for libdir in "$root/usr/lib/x86_64-linux-gnu" "$root/lib/x86_64-linux-gnu"; do
  if [ -d "$libdir" ]; then
    cp -a "$libdir/." "$out/lib/"
  fi
done
if [ -d "$root/usr/lib/python3/dist-packages" ]; then
  mkdir -p "$out/lib/python3/dist-packages"
  cp -a "$root/usr/lib/python3/dist-packages/." "$out/lib/python3/dist-packages/"
fi
rm -rf "$root"
chmod -R u+w "$out"
find "$out" -xtype l -delete
for pc in "$out"/lib/pkgconfig/*.pc "$out"/lib/x86_64-linux-gnu/pkgconfig/*.pc "$out"/share/pkgconfig/*.pc; do
  [ -f "$pc" ] || continue
  sed -i \
    -e "s|^prefix=/usr$|prefix=$out|" \
    -e "s|^exec_prefix=/usr$|exec_prefix=$out|" \
    -e "s|^libdir=.*|libdir=$out/lib|" \
    -e "s|^includedir=.*|includedir=$out/include|" \
    -e "s|/usr/lib/x86_64-linux-gnu|$out/lib|g" \
    -e "s|/usr/libexec|$out/libexec|g" \
    -e "s|/usr/include|$out/include|g" \
    -e "s|/usr/share|$out/share|g" \
    -e "s|/usr/bin|$out/bin|g" \
    -e "s|/lib/x86_64-linux-gnu|/lib|g" \
    -e "/^Requires:/d" \
    -e "/^Requires\.private:/d" \
    "$pc"
done
if command -v glib-compile-schemas >/dev/null 2>&1 && [ -d "$out/share/glib-2.0/schemas" ]; then
  glib-compile-schemas "$out/share/glib-2.0/schemas" 2>/dev/null || true
fi'''
  )
)

_SOURCES = (
  ('adwaita-icon-theme', '0kpbn58fs3w4jx046gicfh5w217d28vx59pr6l7sbzbzm28ij3ak', 'https://archive.ubuntu.com/ubuntu/pool/main/a/adwaita-icon-theme/adwaita-icon-theme_46.0-1_all.deb'),
  ('dconf-gsettings-backend', '0cp77g8v7g2ccwcwj5qw1dvkwd32c64f62r4ns0075nmapwh2s1f', 'https://archive.ubuntu.com/ubuntu/pool/main/d/dconf/dconf-gsettings-backend_0.40.0-4ubuntu0.1_amd64.deb'),
  ('dconf-service', '10fd0cn8q5jnxcnzlys6sh1pn5bp7sz9nqysff1x8a228xrm9gs9', 'https://archive.ubuntu.com/ubuntu/pool/main/d/dconf/dconf-service_0.40.0-4ubuntu0.1_amd64.deb'),
  ('fontconfig', '1rdn9mjvsm022lyj3xfx9hjym1xp8nqlis04i71mnfmi8b7amw6x', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fontconfig/fontconfig_2.15.0-1.1ubuntu2_amd64.deb'),
  ('fontconfig-config', '1grbls2240yiyhy7629s376swicphjf53z8fljvz58cqsaf5gw4x', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fontconfig/fontconfig-config_2.15.0-1.1ubuntu2_amd64.deb'),
  ('fonts-dejavu-core', '0fm71z8yvbwgyfi3dj6s9gwyj45vzsg3diqzajibiwwlq5h9c120', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fonts-dejavu/fonts-dejavu-core_2.37-8_all.deb'),
  ('fonts-dejavu-mono', '16n8aij4chxsn1c76p67mws35q01lgjz1llmnznbfz9hadjrsnca', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fonts-dejavu/fonts-dejavu-mono_2.37-8_all.deb'),
  ('gir1.2-freedesktop', '1rvqn5ii7lrhgzbgvnmc9jjgy6n0l577dhq1bfskkf17qhglz529', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gobject-introspection/gir1.2-freedesktop_1.80.1-1_amd64.deb'),
  ('gir1.2-gdkpixbuf-2.0', '1dcmfbpllw57isrfj3p10z2fic2kvbhcv930crvb7b7pai0pm1v7', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gdk-pixbuf/gir1.2-gdkpixbuf-2.0_2.42.10+dfsg-3ubuntu3.4_amd64.deb'),
  ('gir1.2-girepository-2.0', '16n1m8fbj9lka6hrcgjwmrybsan8y10d7k0437d7p69bxyjd7qzx', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gobject-introspection/gir1.2-girepository-2.0_1.80.1-1_amd64.deb'),
  ('gir1.2-glib-2.0', '0gfx5xhbkz0znp4yszzgly6w18ndqshndfa961idj8nf67627slg', 'https://archive.ubuntu.com/ubuntu/pool/main/g/glib2.0/gir1.2-glib-2.0_2.80.0-6ubuntu3.10_amd64.deb'),
  ('gir1.2-graphene-1.0', '0a97bvl37gplyhv4y9dq9crgridgvx7gqrpgpbkzihbvq957fjnf', 'https://archive.ubuntu.com/ubuntu/pool/main/g/graphene/gir1.2-graphene-1.0_1.10.8-3build2_amd64.deb'),
  ('gir1.2-gtk-4.0', '0ifwvpql0mjs2629mwnpqc7xyy01z2szklj6lwnbjlm6yvfnayh2', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk4/gir1.2-gtk-4.0_4.14.5+ds-0ubuntu0.10_amd64.deb'),
  ('gir1.2-harfbuzz-0.0', '0x7lgim5na9x4s053k52hsihnsw9a26j0pvylv93h86z90n6qzyw', 'https://archive.ubuntu.com/ubuntu/pool/main/h/harfbuzz/gir1.2-harfbuzz-0.0_8.3.0-2ubuntu0.1_amd64.deb'),
  ('gir1.2-pango-1.0', '0v7ihsikpgwr3nx1prxkxvfzjdsj6ig99cy7c3sjqp3p1gccdgg3', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/gir1.2-pango-1.0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('gtk-update-icon-cache', '0g7323mibxasmh2cqxllx1sn74b8xndmzyhy56zwy945s39wsndx', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk+3.0/gtk-update-icon-cache_3.24.41-4ubuntu1.3_amd64.deb'),
  ('hicolor-icon-theme', '19ibzrbcbp8ma2gmwfcw6v5j8cff18f50jgzg0cjcll2hscfn04h', 'https://archive.ubuntu.com/ubuntu/pool/main/h/hicolor-icon-theme/hicolor-icon-theme_0.17-2_all.deb'),
  ('humanity-icon-theme', '1isivl9s1kgb9anf2l12dcj6m0nycvr7jnj5a1zdjswjxg3pdfx9', 'https://archive.ubuntu.com/ubuntu/pool/main/h/humanity-icon-theme/humanity-icon-theme_0.6.16_all.deb'),
  ('init-system-helpers', '005pflp67319j8zmxwn19im52xdcwl7frhybyjdsnk88rvwh3f4f', 'https://archive.ubuntu.com/ubuntu/pool/main/i/init-system-helpers/init-system-helpers_1.66ubuntu1_all.deb'),
  ('libavahi-client3', '1k21q99900fdg237fza4na793i3ara3h2qpj7473arbbnp89n8k4', 'https://archive.ubuntu.com/ubuntu/pool/main/a/avahi/libavahi-client3_0.8-13ubuntu6.3_amd64.deb'),
  ('libavahi-common-data', '07rm29j0swgllzg7mvkmfbc1i2xdy1c51zhh2chgalim8yb9k48y', 'https://archive.ubuntu.com/ubuntu/pool/main/a/avahi/libavahi-common-data_0.8-13ubuntu6.3_amd64.deb'),
  ('libavahi-common3', '0gdrpbdhrv962i961df09d978v0v4s88idm09ngxyym0bdsq1lcs', 'https://archive.ubuntu.com/ubuntu/pool/main/a/avahi/libavahi-common3_0.8-13ubuntu6.3_amd64.deb'),
  ('libblkid1', '0qh5ymfbk5q6sml7367d781v2zr54cjkdy4rs9a7an5by0cifp7w', 'https://archive.ubuntu.com/ubuntu/pool/main/u/util-linux/libblkid1_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libbrotli1', '1pk1miqjp59k2npr2rpdvlvm1v9qsqjhxcxa21shvww1dnl8icbh', 'https://archive.ubuntu.com/ubuntu/pool/main/b/brotli/libbrotli1_1.1.0-2ubuntu0.1_amd64.deb'),
  ('libbsd0', '0vy8wr4hjaxnq9dhs1z4459qvs2b3pxnrgz9cd1gsp5ccc47p1gk', 'https://archive.ubuntu.com/ubuntu/pool/main/libb/libbsd/libbsd0_0.12.1-1build1.1_amd64.deb'),
  ('libbz2-1.0', '0shj91ndh04473ivv419wfscjwrdgldqh0nf5y5h3r8y1fq0ivin', 'https://archive.ubuntu.com/ubuntu/pool/main/b/bzip2/libbz2-1.0_1.0.8-5.1ubuntu0.1_amd64.deb'),
  ('libcairo-gobject2', '00y4x1r8z10r4xbbl0i9vc11qwqapmkf3w57rglwjps58fz3qj7m', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cairo/libcairo-gobject2_1.18.0-3build1_amd64.deb'),
  ('libcairo-script-interpreter2', '055jg6daq1icf4y2xw9if8ci1li8ymm78hnv26kp4rl1gmp4c171', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cairo/libcairo-script-interpreter2_1.18.0-3build1_amd64.deb'),
  ('libcairo2', '0dmvdc7mydyf2hi77zj3ysn2vrsn7c57p4xv9116xzw9d0q0p5cn', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cairo/libcairo2_1.18.0-3build1_amd64.deb'),
  ('libcap2', '0sidvvznpp6m51afrq4q71adqij99wj2z1b2irjjlmb6gk3jgii3', 'https://archive.ubuntu.com/ubuntu/pool/main/libc/libcap2/libcap2_2.66-5ubuntu2.4_amd64.deb'),
  ('libcolord2', '0m9kiqk1i1jsq5s9ip50g8q5jpj59rcicd8k58q0cran5nr8w57g', 'https://archive.ubuntu.com/ubuntu/pool/main/c/colord/libcolord2_1.4.7-1build2_amd64.deb'),
  ('libcom-err2', '1jdv0xkzxf9cla5nw3cmddmxhgh77zjdc6kpizdqdgysawq4vcks', 'https://archive.ubuntu.com/ubuntu/pool/main/e/e2fsprogs/libcom-err2_1.47.0-2.4~exp1ubuntu4.1_amd64.deb'),
  ('libcups2t64', '1hf8rdzmk7dpdfs5flj57h2z6lisni07mmypypqxca7xh6drj54n', 'https://archive.ubuntu.com/ubuntu/pool/main/c/cups/libcups2t64_2.4.7-1.2ubuntu7.17_amd64.deb'),
  ('libdatrie1', '0izl4y3jaagsf5nhgnca4w1pl7srz5p1rkiqpm7sqgj11vj69q8s', 'https://archive.ubuntu.com/ubuntu/pool/main/libd/libdatrie/libdatrie1_0.2.13-3build1_amd64.deb'),
  ('libdbus-1-3', '167869np6k0x325w9dg7av34v1qmr8j8wpazsg0l4r2gvqmbshjm', 'https://archive.ubuntu.com/ubuntu/pool/main/d/dbus/libdbus-1-3_1.14.10-4ubuntu4.2_amd64.deb'),
  ('libdconf1', '014rdl6527332ppsw8f8hsh93sdd227xhssykhaxbh5fzcjkigw6', 'https://archive.ubuntu.com/ubuntu/pool/main/d/dconf/libdconf1_0.40.0-4ubuntu0.1_amd64.deb'),
  ('libdeflate0', '0scjcdl0xzjrqzxq17hnvq3yl3g3na5s8kdqf600bdd9cfgglzcf', 'https://archive.ubuntu.com/ubuntu/pool/main/libd/libdeflate/libdeflate0_1.19-1build1.1_amd64.deb'),
  ('libepoxy0', '07wzsckrcllyh0wpg8wgd2d8bcg9xfskq2bb8whr1f3z9vd59rz2', 'https://archive.ubuntu.com/ubuntu/pool/main/libe/libepoxy/libepoxy0_1.5.10-1build1_amd64.deb'),
  ('libexpat1', '0hm9dig0nj8rv3gmiygjs2f0z50wg2pfbnvjlj0y6ij0a25wnng0', 'https://archive.ubuntu.com/ubuntu/pool/main/e/expat/libexpat1_2.6.1-2ubuntu0.10_amd64.deb'),
  ('libffi8', '18iqy2svv1yaqv8skpj3903ajvjfsb8fzx2138rws26y8ivnlzk3', 'https://archive.ubuntu.com/ubuntu/pool/main/libf/libffi/libffi8_3.4.6-1build1_amd64.deb'),
  ('libfontconfig1', '11nmv39w99fv5fmgay53nz2c7gjyva7gjdjh522dn7q2xz7hbg52', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fontconfig/libfontconfig1_2.15.0-1.1ubuntu2_amd64.deb'),
  ('libfreetype6', '19l8vh5a95wzjfq93azfh9qamv7zyc26zmdj90pzm5v1ban3nvcc', 'https://archive.ubuntu.com/ubuntu/pool/main/f/freetype/libfreetype6_2.13.2+dfsg-1ubuntu0.2_amd64.deb'),
  ('libfribidi0', '07fx8vrkls796fhn2wg7j0js1riqhlkccci6xspxzq4wsdch5mbc', 'https://archive.ubuntu.com/ubuntu/pool/main/f/fribidi/libfribidi0_1.0.13-3build1_amd64.deb'),
  ('libgcrypt20', '02qacnp9gj6w13x052hxg3k9fchxlf5bnvfpspaz5xiwm3m9wywm', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libgcrypt20/libgcrypt20_1.10.3-2ubuntu0.2_amd64.deb'),
  ('libgdk-pixbuf-2.0-0', '0sd532h0kk8q99yr1x4czcpljbl33r3fc0dgx8wyjbafgwbbaarc', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gdk-pixbuf/libgdk-pixbuf-2.0-0_2.42.10+dfsg-3ubuntu3.4_amd64.deb'),
  ('libgdk-pixbuf2.0-common', '1bf1px2dvqlpr0pimbxvcgs7r8mz0y8gr31h9m4a7knp79kz8syh', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gdk-pixbuf/libgdk-pixbuf2.0-common_2.42.10+dfsg-3ubuntu3.4_all.deb'),
  ('libgirepository-1.0-1', '0iz5779hw4aaxmqyzjr13rhkl4ksk15b4qvgyccra8h2qhylzav7', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gobject-introspection/libgirepository-1.0-1_1.80.1-1_amd64.deb'),
  ('libgles2', '1b3zz5i6q1ix6l9nz4g3y0ifv3bsbycpgkkw5x981fzfl9wjvv4x', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libgles2_1.7.0-1build1_amd64.deb'),
  ('libglib2.0-0t64', '1wqd34bgfqdbjm7kxlkdgcjwfqxk0axydfpx0bidydjvcl7na6zz', 'https://archive.ubuntu.com/ubuntu/pool/main/g/glib2.0/libglib2.0-0t64_2.80.0-6ubuntu3.10_amd64.deb'),
  ('libglvnd0', '10jy7ljxhs6pizz0zlq4q7baqlnswvwy0sh88kxjng7pfiyf1x9k', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libglvnd/libglvnd0_1.7.0-1build1_amd64.deb'),
  ('libgmp10', '03dfycimkhpldld7fd0bikqmplvs8z9xiaapycrip3psbm88lpr8', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gmp/libgmp10_6.3.0+dfsg-2ubuntu6.1_amd64.deb'),
  ('libgnutls30t64', '1qljnq8wj98vddkn61yzljkmm40zjdgp86f0zavscphc4rb4g55q', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gnutls28/libgnutls30t64_3.8.3-1.1ubuntu3.6_amd64.deb'),
  ('libgpg-error0', '1vvs016vbpm2p23l25ndpsyblz6nfg31vi957wva0wqa33l4wrck', 'https://archive.ubuntu.com/ubuntu/pool/main/libg/libgpg-error/libgpg-error0_1.47-3build2.1_amd64.deb'),
  ('libgraphene-1.0-0', '1zz8mxmlb162hypw8pyqm899a217j9ik1klc6qmbsc7z7cbw8xjj', 'https://archive.ubuntu.com/ubuntu/pool/main/g/graphene/libgraphene-1.0-0_1.10.8-3build2_amd64.deb'),
  ('libgraphite2-3', '1jqlx6xx3w4pnc7f4y4w9cgk9yk93mam1xf2ww763mkhcq7yl4r4', 'https://archive.ubuntu.com/ubuntu/pool/main/g/graphite2/libgraphite2-3_1.3.14-2ubuntu0.24.04.1_amd64.deb'),
  ('libgssapi-krb5-2', '02yp7cfyk892q284q8n748pfh3qid3z5sdv3lwv39k4nxr0qkcsv', 'https://archive.ubuntu.com/ubuntu/pool/main/k/krb5/libgssapi-krb5-2_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libgtk-4-1', '0kx2248ngdckni65cc7z8kml2qlyzlsnk464svrjcjnk6cg8cq93', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk4/libgtk-4-1_4.14.5+ds-0ubuntu0.10_amd64.deb'),
  ('libgtk-4-common', '1vdj1d60g06caqy8cag3bk933m6s6i9180zdy1imdc3nsjz2r9n4', 'https://archive.ubuntu.com/ubuntu/pool/main/g/gtk4/libgtk-4-common_4.14.5+ds-0ubuntu0.10_all.deb'),
  ('libharfbuzz-gobject0', '19f4qp0smai8n9xr8garcl3irmljml48d1cfm772iymj6v8mab0j', 'https://archive.ubuntu.com/ubuntu/pool/main/h/harfbuzz/libharfbuzz-gobject0_8.3.0-2ubuntu0.1_amd64.deb'),
  ('libharfbuzz0b', '1mbsszcgvf6qpq2b6jy6llz5jpqlnba8prp87my8ypln96wm0brm', 'https://archive.ubuntu.com/ubuntu/pool/main/h/harfbuzz/libharfbuzz0b_8.3.0-2ubuntu0.1_amd64.deb'),
  ('libhogweed6t64', '16zln34ls8dpa3swp6b716vflvxwdw26fdck3h70dacvsklzgdd9', 'https://archive.ubuntu.com/ubuntu/pool/main/n/nettle/libhogweed6t64_3.9.1-2.2build1.1_amd64.deb'),
  ('libicu74', '1l28jp90mylwg5f7b82j533nm3502zm80jr4svnm5bfv0cmznzwg', 'https://archive.ubuntu.com/ubuntu/pool/main/i/icu/libicu74_74.2-1ubuntu3.3_amd64.deb'),
  ('libidn2-0', '1lvppqa8rrrs8b89nx178v8s5ja7lm3xw5c1ymjkp8lmy06x3gs6', 'https://archive.ubuntu.com/ubuntu/pool/main/libi/libidn2/libidn2-0_2.3.7-2build1.1_amd64.deb'),
  ('libjbig0', '0nhpijvr03a8ijl2c1h7mx2wz188r6a67xb0mn314fi1hq57cjh7', 'https://archive.ubuntu.com/ubuntu/pool/main/j/jbigkit/libjbig0_2.1-6.1ubuntu2_amd64.deb'),
  ('libjpeg-turbo8', '1ch08nn2s5l3w4jm0sig09rmm2fz5izfsakxg3xqh5laphimp2zn', 'https://archive.ubuntu.com/ubuntu/pool/main/libj/libjpeg-turbo/libjpeg-turbo8_2.1.5-2ubuntu2_amd64.deb'),
  ('libjpeg8', '1jdarvcv6l5l5ylpqfs247j9g96xl1l6v82qy4mgdp9bjy1dcvjd', 'https://archive.ubuntu.com/ubuntu/pool/main/libj/libjpeg8-empty/libjpeg8_8c-2ubuntu11_amd64.deb'),
  ('libk5crypto3', '0khgvfmbcrmrr1da4bmhrhr5a5rfca1fjph1l3ldll6vxx58vfra', 'https://archive.ubuntu.com/ubuntu/pool/main/k/krb5/libk5crypto3_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libkeyutils1', '12isd04xb0h3za7bq02ccrccf8rc0ar6z5fzdkj7k08jn2cg2y86', 'https://archive.ubuntu.com/ubuntu/pool/main/k/keyutils/libkeyutils1_1.6.3-3build1_amd64.deb'),
  ('libkrb5-3', '0f7z316z2sld4da1fll1c7zkffhnyqy04jl8h8qc5k6jd9f338yf', 'https://archive.ubuntu.com/ubuntu/pool/main/k/krb5/libkrb5-3_1.20.1-6ubuntu2.13_amd64.deb'),
  ('libkrb5support0', '0nh0kyljyvm7ispmzm95nvhb5zrgiwmgmn27wi7hgccha4yganqy', 'https://archive.ubuntu.com/ubuntu/pool/main/k/krb5/libkrb5support0_1.20.1-6ubuntu2.13_amd64.deb'),
  ('liblcms2-2', '07d7mp6y251s9s3hfckg1mbrhhwgqkr7930m79rc8ddcap76i0zl', 'https://archive.ubuntu.com/ubuntu/pool/main/l/lcms2/liblcms2-2_2.14-2ubuntu0.1_amd64.deb'),
  ('liblerc4', '1ryhlnq26b41jzl3jbwnx6f58k9zbxzpbws4npv68rf553xdpfgi', 'https://archive.ubuntu.com/ubuntu/pool/main/l/lerc/liblerc4_4.0.0+ds-4ubuntu2_amd64.deb'),
  ('liblz4-1', '1bfb9r6sc2bjam5r5hh2qhml66xhsx0wjlgypxg2viaw1lkk34ri', 'https://archive.ubuntu.com/ubuntu/pool/main/l/lz4/liblz4-1_1.9.4-1build1.1_amd64.deb'),
  ('liblzma5', '0rr1wl5bv6nmx08410195xmlrib15kl33a227wfy4cck6fi5vksv', 'https://archive.ubuntu.com/ubuntu/pool/main/x/xz-utils/liblzma5_5.6.1+really5.4.5-1ubuntu0.4_amd64.deb'),
  ('liblzo2-2', '0kj51nfjy3db5qn30y0wcspq0q465chnizjcvfw3hc81aphkplg0', 'https://archive.ubuntu.com/ubuntu/pool/main/l/lzo2/liblzo2-2_2.10-2build4_amd64.deb'),
  ('libmd0', '1rqffa6hwb7dy6zxyz7rwzin4wc5ah2slngcaypnl98zqk9h3fp5', 'https://archive.ubuntu.com/ubuntu/pool/main/libm/libmd/libmd0_1.1.0-2build1.1_amd64.deb'),
  ('libmount1', '0yzl1fcn6ib6mvys4nc1z8ncx1vlmf4qwmq758bnfha6qrsr6bds', 'https://archive.ubuntu.com/ubuntu/pool/main/u/util-linux/libmount1_2.39.3-9ubuntu6.7_amd64.deb'),
  ('libncursesw6', '0s691zgd0jal9g7xj5ad65l6yxv85zywm034yrqds7axfn49972p', 'https://archive.ubuntu.com/ubuntu/pool/main/n/ncurses/libncursesw6_6.4+20240113-1ubuntu2.2_amd64.deb'),
  ('libnettle8t64', '0vs0ldy135b4qqqwd5xqrsxrfv306fscl77m10zhhcr6jz0zp5vd', 'https://archive.ubuntu.com/ubuntu/pool/main/n/nettle/libnettle8t64_3.9.1-2.2build1.1_amd64.deb'),
  ('libp11-kit0', '1wkv8x7xjmmd8d93z620vipdbg13hqmsbyid97qzb2cxq7m8mig7', 'https://archive.ubuntu.com/ubuntu/pool/main/p/p11-kit/libp11-kit0_0.25.3-4ubuntu2.2_amd64.deb'),
  ('libpango-1.0-0', '03ff81zazk2g0w7lgp82ma2jhavi5vc3lm4jy62rx2x75h59jhlg', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/libpango-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpangocairo-1.0-0', '1mrqb5vib57d8ik896ya81zqp3yaf92v6z706wj87jlsl3g585rp', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/libpangocairo-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpangoft2-1.0-0', '19p9x0rln6byzcbf7bb7a0m0i9mj8q965pzqd28888ky8rlv0cb4', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/libpangoft2-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpangoxft-1.0-0', '0ggba0sgw16djn9w59h68b8n4f7ij32mqiaj92yc3ry4cbb1v6h8', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pango1.0/libpangoxft-1.0-0_1.52.1+ds-1ubuntu0.24.04.1_amd64.deb'),
  ('libpcre2-8-0', '1slmcvjps84pp7ashfn9qcp57v685v3m09m9gq1np7cpgv5sf7gl', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pcre2/libpcre2-8-0_10.42-4ubuntu2.2_amd64.deb'),
  ('libpixman-1-0', '089l47dp14iivz6kq79wh17bh266pw4axmcxmgp1aij29hf97hnr', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pixman/libpixman-1-0_0.42.2-1build1_amd64.deb'),
  ('libpng16-16t64', '0v14gfd1l0mlww0p10h5kdgwbb7a0s7v3rlqpb720a4v12xnlgc6', 'https://archive.ubuntu.com/ubuntu/pool/main/libp/libpng1.6/libpng16-16t64_1.6.43-5ubuntu0.7_amd64.deb'),
  ('libproc2-0', '0a6j6kd790yvha99lsip29g190mij9dbn2p20s70gnywdmjy4wwa', 'https://archive.ubuntu.com/ubuntu/pool/main/p/procps/libproc2-0_4.0.4-4ubuntu3.3_amd64.deb'),
  ('libselinux1', '06cdk0bwdz91fscd4kv3wpfxl76yhh73wxaa9iv1gvs6dz1adfka', 'https://archive.ubuntu.com/ubuntu/pool/main/libs/libselinux/libselinux1_3.5-2ubuntu2.1_amd64.deb'),
  ('libsharpyuv0', '149702ih2r6jd2i6ra9yy6rngz01hbiqiahk4cck97av9r4n65sf', 'https://archive.ubuntu.com/ubuntu/pool/main/libw/libwebp/libsharpyuv0_1.3.2-0.4build3_amd64.deb'),
  ('libssl3t64', '1fa941196dl6473s36d6v9bjq8gzlkvb07kqrv0kgd84d6443jf2', 'https://archive.ubuntu.com/ubuntu/pool/main/o/openssl/libssl3t64_3.0.13-0ubuntu3.18_amd64.deb'),
  ('libsystemd0', '07hnpznr8cfvrbdzqbq324h2z004aj08h8jcyg1ajrj30gbq669l', 'https://archive.ubuntu.com/ubuntu/pool/main/s/systemd/libsystemd0_255.4-1ubuntu8.19_amd64.deb'),
  ('libtasn1-6', '1rxx0jhxz361kvfz1h5qa0xay0h8pfkzqnys7d9fllpr8b8rlb7q', 'https://archive.ubuntu.com/ubuntu/pool/main/libt/libtasn1-6/libtasn1-6_4.19.0-3ubuntu0.24.04.2_amd64.deb'),
  ('libthai-data', '1dzzkgrirp6cvp6xmlc4vf6kbii197v3nzzddf0rf2r92jkx8db0', 'https://archive.ubuntu.com/ubuntu/pool/main/libt/libthai/libthai-data_0.1.29-2build1_all.deb'),
  ('libthai0', '022mmzk4m97l9q9ddj8xs3l70r5a00c1ajb49rvlnjpqqm2p1njs', 'https://archive.ubuntu.com/ubuntu/pool/main/libt/libthai/libthai0_0.1.29-2build1_amd64.deb'),
  ('libtiff6', '1phaxycn68fbx8iaa3v8p4wffaij9an5s4dqgysrb0n08zwv1ryz', 'https://archive.ubuntu.com/ubuntu/pool/main/t/tiff/libtiff6_4.5.1+git230720-4ubuntu2.7_amd64.deb'),
  ('libtinfo6', '1n83zw4s81g33rz0c2iri9hi5yx3ns5j1gdyx9rx4qdbppr6symn', 'https://archive.ubuntu.com/ubuntu/pool/main/n/ncurses/libtinfo6_6.4+20240113-1ubuntu2.2_amd64.deb'),
  ('libudev1', '0q4jpf41r5dzzjn3lpmdrndx8w6yyczm0l0sp7bsbxkiilqdrfds', 'https://archive.ubuntu.com/ubuntu/pool/main/s/systemd/libudev1_255.4-1ubuntu8.19_amd64.deb'),
  ('libunistring5', '18v5p03qxa2mpa2k2yvqyv4q7vsnsn2bgjd9l7xk6ipmnmbpcg90', 'https://archive.ubuntu.com/ubuntu/pool/main/libu/libunistring/libunistring5_1.1-2build1.1_amd64.deb'),
  ('libvulkan1', '0x1g49mdc9saqjq8h9pcdwwvsq0bcnpcg514x8kjyi318j7zxx6c', 'https://archive.ubuntu.com/ubuntu/pool/main/v/vulkan-loader/libvulkan1_1.3.275.0-1build1_amd64.deb'),
  ('libwayland-client0', '07c8hw1sk27v2cpzy1zg6lzgx3q5xc0qyips4bm9n53m3paaxw3a', 'https://archive.ubuntu.com/ubuntu/pool/main/w/wayland/libwayland-client0_1.22.0-2.1build1_amd64.deb'),
  ('libwayland-egl1', '05ig7g7f6k2yiaiqhbzdm2fd7czfakcqz3qvanhf0a34fz91gkbn', 'https://archive.ubuntu.com/ubuntu/pool/main/w/wayland/libwayland-egl1_1.22.0-2.1build1_amd64.deb'),
  ('libwebp7', '11143karb1wm3d8mhnaqsqkr7cpk6516b54p37vk3idvy0wn8vy8', 'https://archive.ubuntu.com/ubuntu/pool/main/libw/libwebp/libwebp7_1.3.2-0.4build3_amd64.deb'),
  ('libx11-6', '1cqqsj1q097j8vxbslgd8kv420vnm5y5i02ck5brl6h8fwsgf0li', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libx11/libx11-6_1.8.7-1ubuntu0.1_amd64.deb'),
  ('libx11-data', '02v3x7wncaw6lmpay7425lyn5vgakzjfwjgxwjxf0y3iirx0zdsw', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libx11/libx11-data_1.8.7-1ubuntu0.1_all.deb'),
  ('libxau6', '102w3k70hgr957hfbxx9a90hh1lh7pdf1szdrax968x6s7qjj3g4', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxau/libxau6_1.0.9-1build6_amd64.deb'),
  ('libxcb-render0', '1ibjq8amj002755jnjn5lknnpyvihdp215p4l9g3ns8sidka10vx', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb-render0_1.15-1ubuntu2_amd64.deb'),
  ('libxcb-shm0', '0993vx6bwl6fwhznnr4s5n9j178xnvwx6f99q92bmwarsj015792', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb-shm0_1.15-1ubuntu2_amd64.deb'),
  ('libxcb1', '0n7shyb4pvb6p4k38yli3p2i8fscqfpjiw0vdwr9hwxd24fn3ip1', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcb/libxcb1_1.15-1ubuntu2_amd64.deb'),
  ('libxcursor1', '0kghx7v48rx0whlfq2hzi4yy89hic4rickig1pz44kj547kfwjqs', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxcursor/libxcursor1_1.2.1-1build1_amd64.deb'),
  ('libxdamage1', '1v9mdlv9vs63zw54j03m69knzj9x0jfbngpmiv9fp5p94przm4b8', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxdamage/libxdamage1_1.1.6-1build1_amd64.deb'),
  ('libxdmcp6', '1fs2xvlcxranq6c8yzhl4agm48mgh1lmxyfh6igs9qhww7y3dlxw', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxdmcp/libxdmcp6_1.1.3-0ubuntu6_amd64.deb'),
  ('libxext6', '0yan538q0bsx54nv9qsypk356k2qh44wdf1knyvxgsgcm5lkjy25', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxext/libxext6_1.3.4-1build2_amd64.deb'),
  ('libxfixes3', '0jjy8n993rhj1h3qbr75l74qlg2ibzs0pkf006g28qyhrif03q8f', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxfixes/libxfixes3_6.0.0-2build1_amd64.deb'),
  ('libxft2', '0fh91d4dsxc3lngkhkhfzjf7jqvwxqhbw766c2r771qbbhjz7x5l', 'https://archive.ubuntu.com/ubuntu/pool/main/x/xft/libxft2_2.3.6-1build1_amd64.deb'),
  ('libxi6', '0jp5v9lq5j7c1magshbibywi79af83nsk6zvc754bacj0fg2282q', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxi/libxi6_1.8.1-1ubuntu0.2_amd64.deb'),
  ('libxinerama1', '0fgj37k60xl802g5pavbhaiy8linrbs8mx0vyhaf61mvzlz3mjf8', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxinerama/libxinerama1_1.1.4-3build1_amd64.deb'),
  ('libxkbcommon0', '0r6n49v62ykq3ifcnzj010ww4c665j3hpchwd8ll1dgg4fsax71b', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxkbcommon/libxkbcommon0_1.6.0-1build1_amd64.deb'),
  ('libxml2', '1l9aw6b8hnyk1d0929syx2qcxhviml6f8rg385bn0vqybkw6b865', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxml2/libxml2_2.9.14+dfsg-1.3ubuntu3.10_amd64.deb'),
  ('libxrandr2', '0v95sr0wsqdnlrf5w3aaawvcp4d13qixjhfjiasj8msgb5g5m5gj', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxrandr/libxrandr2_1.5.2-2build1_amd64.deb'),
  ('libxrender1', '0fdxapzal7mbjhc9hz9id8y8mqs49srdgbi2ar8pfp5w61zxmyvd', 'https://archive.ubuntu.com/ubuntu/pool/main/libx/libxrender/libxrender1_0.9.10-1.1ubuntu0.1_amd64.deb'),
  ('libzstd1', '1nsb24yffxxsh1366fmc6w7l67wgbk2y5m620q36zrn7vx3fgzg1', 'https://archive.ubuntu.com/ubuntu/pool/main/libz/libzstd/libzstd1_1.5.5+dfsg2-2ubuntu0.1_amd64.deb'),
  ('procps', '198pdij25qnrghaiil8vi0w0s8aga54rpncfi8bh8n18y3pvmmq8', 'https://archive.ubuntu.com/ubuntu/pool/main/p/procps/procps_4.0.4-4ubuntu3.3_amd64.deb'),
  ('python3-cairo', '04qb009m55h5jmjp2lh3jfv1wv7riyaxv19p2r1m8ymsa5qlrc4j', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pycairo/python3-cairo_1.25.1-2build2_amd64.deb'),
  ('python3-gi', '1n2bkp8qjriz2kz511630r5bv0xzmfwqc2a84lbq1ddkiafsss9a', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pygobject/python3-gi_3.48.2-1_amd64.deb'),
  ('python3-gi-cairo', '010wr4wxhgsqp8z2spb64d15lqx2kn66wzyvbkag0rynj7hlifwk', 'https://archive.ubuntu.com/ubuntu/pool/main/p/pygobject/python3-gi-cairo_3.48.2-1_amd64.deb'),
  ('shared-mime-info', '1niz8n0g8k6i8zfk59y8lzp1wlr5x1l6nv46hylvz6dbj6i4wxvs', 'https://archive.ubuntu.com/ubuntu/pool/main/s/shared-mime-info/shared-mime-info_2.4-4_amd64.deb'),
  ('ubuntu-mono', '1nsci64yhg75pcl8ziw8b1b9jhqwz9abhkap58yja2qp217i2n1s', 'https://archive.ubuntu.com/ubuntu/pool/main/u/ubuntu-themes/ubuntu-mono_24.04-0ubuntu1_all.deb'),
  ('xkb-data', '0jh1s0n8xn8bdpn0cqyfp352d221m2v5d7j8xifz7kan9h5jm7z9', 'https://archive.ubuntu.com/ubuntu/pool/main/x/xkeyboard-config/xkb-data_2.41-2ubuntu1.1_all.deb'),
  ('zlib1g', '1yfxzda1g3ll69s2p9p3k4ig1f4crhc2695v3li6i58kvv44jqip', 'https://archive.ubuntu.com/ubuntu/pool/main/z/zlib/zlib1g_1.3.dfsg-3.1ubuntu2.3_amd64.deb'),
)

nix_nmgui_deps = package(
  name='nmgui-deps',
  version='1.0.0',
  sources=tuple(
    origin(name=name, sha256=sha256, url=url)
    for name, sha256, url in _SOURCES
  ),
  build_system=trivial_build_system,
  phases=Phases.of(Phase('install', (_INSTALL,))),
  impure_host_toolchain=True,
  synopsis='Ubuntu runtime libraries for nmgui (GTK 4 and PyGObject)',
  home_page='https://www.ubuntu.com/',
  license='GPL-3.0-or-later',
)
