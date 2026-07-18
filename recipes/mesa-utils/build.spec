---
name: mesa-utils
version: 9.0.0
src: https://archive.mesa3d.org/demos/mesa-demos-{version}.tar.xz
depends: [mesa, freeglut]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr -Dgles1=disabled ..

ninja

# Install
mkdir -p $PKG_DIR/usr/bin
DESTDIR=$PWD/temp ninja install
