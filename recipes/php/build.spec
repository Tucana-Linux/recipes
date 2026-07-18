---
name: php
version: 8.4.11
src: https://www.php.net/distributions/php-{version}.tar.xz
depends: [apache, libxml2, curl, zip, pcre2]
---
# Get Package

# Build

./configure --prefix=/usr                \
            --sysconfdir=/etc            \
            --localstatedir=/var         \
            --datadir=/usr/share/php     \
            --mandir=/usr/share/man      \
            --without-pear               \
            --enable-fpm                 \
            --with-fpm-user=apache       \
            --with-fpm-group=apache      \
            --with-config-file-path=/etc \
            --with-zlib                  \
            --enable-bcmath              \
            --with-bz2                   \
            --enable-calendar            \
            --enable-dba=shared          \
            --with-gdbm                  \
            --with-gmp                   \
            --enable-ftp                 \
            --with-gettext               \
            --enable-mbstring            \
            --disable-mbregex            \
            --with-readline    

make 

# Install
sudo make INSTALL_ROOT=$PKG_DIR install
mkdir -p $PKG_DIR/etc
install -v -m644 php.ini-production $PKG_DIR/etc/php.ini &&
install -v -m755 -d /usr/share/doc/php &&
install -v -m644    CODING_STANDARDS* EXTENSIONS NEWS README* UPGRADING* \
                    /usr/share/doc/php

install -D -m644 sapi/fpm/php-fpm.service "$PKG_DIR/usr/lib/systemd/system/php-fpm.service"
