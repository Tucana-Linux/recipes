---
name: libdisplay-info
version: 0.3.0
src: https://gitlab.freedesktop.org/emersion/libdisplay-info/-/archive/{version}/libdisplay-info-{version}.tar.gz
make_depends: [hwdata, meson, ninja]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
