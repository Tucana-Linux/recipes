---
name: mailutils
version: 3.21
src: https://gnu.mirror.constant.com/mailutils/mailutils-{version}.tar.xz
depends: [gnutls, cyrus-sasl, pam, openldap-client]
patches:
  - 0001-mailutils-gcc-15-fix.patch
---
# Get Package

# Build
./configure --prefix=/usr --with-gnutls --disable-python

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
