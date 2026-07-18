---
name: gpgme
version: 2.0.1
src: https://www.gnupg.org/ftp/gcrypt/gpgme/gpgme-{version}.tar.bz2
depends: [libassuan]
---
# Get Package

# Build

./configure --prefix=/usr --disable-gpg-test

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
