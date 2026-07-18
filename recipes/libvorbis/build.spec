---
name: libvorbis
version: 1.3.7
src: https://downloads.xiph.org/releases/vorbis/libvorbis-{version}.tar.xz
depends: [libogg]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
