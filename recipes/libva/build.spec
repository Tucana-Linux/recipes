---
name: libva
version: 2.23.0
src: https://github.com/intel/libva/archive/{version}/libva-{version}.tar.gz
depends: [mesa, libdrm]
---
# Get Package

# Build

cd build &&

meson setup --prefix=/usr --buildtype=release ..
ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
