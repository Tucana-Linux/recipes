---
name: mtdev
version: 1.1.7
src: https://bitmath.org/code/mtdev/mtdev-{version}.tar.bz2
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
