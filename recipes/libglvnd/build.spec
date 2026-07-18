---
name: libglvnd
version: 1.7.0
src: https://gitlab.freedesktop.org/glvnd/libglvnd/-/archive/v{version}/libglvnd-v{version}.tar.gz
depends: [libXext]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release -Dgles1=true

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
