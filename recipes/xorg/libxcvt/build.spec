---
name: libxcvt
version: 0.1.3
src: https://www.x.org/pub/individual/lib/libxcvt-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
