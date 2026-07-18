---
name: glu
version: 9.0.3
src: https://archive.mesa3d.org//glu/glu-{version}.tar.xz
depends: [mesa]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr -Dgl_provider=gl --buildtype=release .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
