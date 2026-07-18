---
name: libatasmart
version: 0.19
src: https://0pointer.de/public/libatasmart-{version}.tar.xz
---
#ARCH_PKG=libatasmart
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
