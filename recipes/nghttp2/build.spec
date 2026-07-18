---
name: nghttp2
version: 1.68.1
src: https://github.com/nghttp2/nghttp2/releases/download/v{version}/nghttp2-{version}.tar.xz
depends: [libxml2]
---
# Get Package

# Build

./configure --prefix=/usr     \
            --disable-static  \
            --enable-lib-only \
            --docdir=/usr/share/doc/nghttp2-1.48.0

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
