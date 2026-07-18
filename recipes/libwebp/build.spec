---
name: libwebp
version: 1.6.0
src: http://downloads.webmproject.org/releases/webp/libwebp-{version}.tar.gz
depends: [libjpeg-turbo, libpng, libtiff, sdl]
---
#UPDATESPECIAL

# Get Package

# Build

./configure --prefix=/usr           \
            --enable-libwebpmux     \
            --enable-libwebpdemux   \
            --enable-libwebpdecoder \
            --enable-libwebpextras  \
            --enable-swap-16bit-csp \
            --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
