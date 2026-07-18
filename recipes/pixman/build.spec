---
name: pixman
version: 0.46.4
src: https://www.cairographics.org/releases/pixman-{version}.tar.gz
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
