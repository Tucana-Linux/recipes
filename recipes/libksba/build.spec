---
name: libksba
version: 1.6.4
src: https://www.gnupg.org/ftp/gcrypt/libksba/libksba-{version}.tar.bz2
depends: [libgpg-error]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
