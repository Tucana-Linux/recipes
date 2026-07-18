---
name: fltk
version: 1.4.4
src: https://github.com/fltk/fltk/releases/download/release-{version}/fltk-{version}-source.tar.gz
depends: [xorg-libs, hicolor-icons, libjpeg-turbo, libpng]
---
# Get Package

# Build
sed -i -e '/cat./d' documentation/Makefile  

./configure --prefix=/usr    \
            --enable-shared 

make 

# Install
sudo make DESTDIR=$PKG_DIR docdir=/usr/share/doc/fltk-$PKG_VER install
sudo make docdir=/usr/share/doc/fltk-$PKG_VER install
