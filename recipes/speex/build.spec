---
name: speex
version: 1.2.1
src: https://downloads.xiph.org/releases/speex/speex-{version}.tar.gz
depends: [libogg]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/speex-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
