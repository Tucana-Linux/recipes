---
name: libinput
version: 1.31.1
src: https://gitlab.freedesktop.org/libinput/libinput/-/archive/{version}/libinput-{version}.tar.gz
depends: [libevdev, mtdev]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr    \
            --buildtype=release      \
            -Ddebug-gui=false        \
            -Dtests=false            \
            -Dlibwacom=false         \
            -Dudev-dir=/usr/lib/udev \
            ..                  

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
