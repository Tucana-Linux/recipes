---
name: imagemagick
version: 7.1.2-18
src: https://github.com/ImageMagick/ImageMagick/archive/refs/tags/{version}.tar.gz
depends: [xorg-libs, lcms, jasper, libjpeg-turbo, libpng, libraw, librsvg, openjpeg, libtool, libheif]
---
#TAG_OVERRIDE

# Get Package

# Build
autoreconf -fiv
./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --enable-hdri     \
            --with-modules    \
            --with-perl       \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
