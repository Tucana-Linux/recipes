---
name: zlib
version: 1.3.2
src: https://zlib.net/zlib-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

#Strip Binary
strip $PKG_DIR/usr/lib/libz.so.$PKG_VER
