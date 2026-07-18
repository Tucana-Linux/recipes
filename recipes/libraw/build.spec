---
name: libraw
version: 0.22.1
src: https://www.libraw.org/data/LibRaw-{version}.tar.gz
depends: [libjpeg-turbo, jasper, lcms]
---
#ARCH_PKG=libraw
#ARCH_VAR=pkgver

# Get Package

# Build

autoreconf -fiv              &&
./configure --prefix=/usr    \
            --enable-jpeg    \
            --enable-jasper  \
            --enable-lcms    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
