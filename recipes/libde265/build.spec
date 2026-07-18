---
name: libde265
version: 1.0.16
src: https://github.com/strukturag/libde265/releases/download/v{version}/libde265-{version}.tar.gz
depends: [libgcc, x265]
---
# Get Package

# Build

./configure --prefix=/usr --enable-static=no

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
