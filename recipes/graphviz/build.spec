---
name: graphviz
version: 14.1.2
src: https://gitlab.com/graphviz/graphviz/-/archive/{version}/graphviz-{version}.tar.bz2
depends: [lua, pango, cairo, xorg-libs, libjpeg-turbo, libpng, libtool]
---
# Get Package

# Build

sed -i '/LIBPOSTFIX="64"/s/64//' configure.ac &&

./autogen.sh              &&
./configure --prefix=/usr \
            --disable-php \
            --docdir=/usr/share/doc/graphviz-$PKG_VER
sed -i "s/0/$(date +%Y%m%d)/" builddate.h

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
