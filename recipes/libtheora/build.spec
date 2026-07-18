---
name: libtheora
version: 1.2.0
src: https://downloads.xiph.org/releases/theora/libtheora-{version}.tar.xz
depends: [libogg, libvorbis]
---
# Get Package

# Build

sed -i 's/png_\(sizeof\)/\1/g' examples/png2theora.c 

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
