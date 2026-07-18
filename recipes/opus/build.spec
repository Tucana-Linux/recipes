---
name: opus
version: 1.3.1
src: https://archive.mozilla.org/pub/opus/opus-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/opus-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
