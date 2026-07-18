---
name: freetype2
version: 2.14.3
src: https://downloads.sourceforge.net/freetype/freetype-{version}.tar.xz
depends: [harfbuzz, libpng, which]
---
# Get Package

# Build

sed -ri "s:.*(AUX_MODULES.*valid):\1:" modules.cfg &&

sed -r "s:.*(#.*SUBPIXEL_RENDERING) .*:\1:" \
    -i include/freetype/config/ftoption.h 

./configure --prefix=/usr --enable-freetype-config --disable-static

make 

# Install
sudo  make DESTDIR=$PKG_DIR install
sudo make install
