---
name: libogg
version: 1.3.6
src: https://downloads.xiph.org/releases/ogg/libogg-{version}.tar.xz
---
# Get Package

# Build
./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
