---
name: libdaemon
version: 0.14
src: https://0pointer.de/lennart/projects/libdaemon/libdaemon-{version}.tar.gz
---
#ARCH_PKG=libdaemon
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
