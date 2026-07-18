---
name: apache
version: 2.4.66
src: https://archive.apache.org/dist/httpd/httpd-{version}.tar.bz2
depends: [apr-util, nghttp2, openssl, pcre2, zlib, libxcrypt]
---
# Thanks LFS for systemd units
# Get Package

# Build

sed '/dir.*CFG_PREFIX/s@^@#@' -i support/apxs.in              &&

sed -e '/HTTPD_ROOT/s:${ap_prefix}:/etc/httpd:'       \
    -e '/SERVER_CONFIG_FILE/s:${rel_sysconfdir}/::'   \
    -e '/AP_TYPES_CONFIG_FILE/s:${rel_sysconfdir}/::' \
    -i configure  &&

./configure --enable-authnz-fcgi                              \
            --enable-mods-shared="all cgi"                    \
            --enable-mpms-shared=all                          \
            --enable-suexec=shared                            \
            --with-apr=/usr/bin/apr-1-config                  \
            --with-apr-util=/usr/bin/apu-1-config             \
            --with-suexec-bin=/usr/lib/httpd/suexec           \
            --with-suexec-caller=apache                       \
            --with-suexec-docroot=/srv/www                    \
            --with-suexec-logfile=/var/log/httpd/suexec.log   \
            --with-suexec-uidmin=100                          \
            --with-suexec-userdir=public_html   

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mv -v $PKG_DIR/usr/sbin/suexec $PKG_DIR/usr/lib/httpd/suexec &&
chgrp apache           $PKG_DIR/usr/lib/httpd/suexec &&
chmod 4754             $PKG_DIR/usr/lib/httpd/suexec
