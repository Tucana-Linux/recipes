---
name: apr
version: 1.7.6
src: https://archive.apache.org/dist/apr/apr-{version}.tar.bz2
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --with-installbuilddir=/usr/share/apr-1/build

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
