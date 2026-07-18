---
name: cyrus-sasl
version: 2.1.28
src: https://github.com/cyrusimap/cyrus-sasl/releases/download/cyrus-sasl-{version}/cyrus-sasl-{version}.tar.gz
depends: [berkeley-db]
---
# Get Package

# Build

./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --enable-auth-sasldb \
            --with-dbpath=/var/lib/sasl/sasldb2 \
            --with-sphinx-build=no              \
            --with-saslauthd=/var/run/saslauthd &&
make -j1

# Install
install -v -dm755                          $PKG_DIR/usr/share/doc/cyrus-sasl-$PKG_VER/html &&
install -v -m644  saslauthd/LDAP_SASLAUTHD $PKG_DIR/usr/share/doc/cyrus-sasl-$PKG_VER      &&
install -v -m644  doc/legacy/*.html        $PKG_DIR/usr/share/doc/cyrus-sasl-$PKG_VER/html &&
install -v -dm700 /var/lib/sasl
sudo make DESTDIR=$PKG_DIR install
