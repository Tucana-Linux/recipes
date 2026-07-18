---
name: libassuan
version: 3.0.2
src: https://www.gnupg.org/ftp/gcrypt/libassuan/libassuan-{version}.tar.bz2
depends: [libgpg-error]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
