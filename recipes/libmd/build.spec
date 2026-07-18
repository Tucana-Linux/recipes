---
name: libmd
version: 1.1.0
src: https://libbsd.freedesktop.org/releases/libmd-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
