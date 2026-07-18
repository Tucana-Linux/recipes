---
name: dovecot
version: 2.4.3
src: https://www.dovecot.org/releases/2.4/dovecot-{version}.tar.gz
depends: [pam, libtirpc, cyrus-sasl, icu, libcap, sqlite]
make_depends: [lua, openldap, mariadb, sqlite]
---
# Get Package

# Build

./configure --prefix=/usr \
            --sysconfdir=/etc \
	    --localstatedir=/var \
	    --with-lua=no \
	    --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

cp ../postinst $PKG_DIR/postinst
