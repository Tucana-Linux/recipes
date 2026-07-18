---
name: pkcs11-helper
version: 1.31.0
src: https://github.com/OpenSC/pkcs11-helper/releases/download/pkcs11-helper-{version}/pkcs11-helper-{version}.tar.bz2
depends: [gnutls, nss, openssl]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
