---
name: libei
version: 1.5.0
src: https://gitlab.freedesktop.org/libinput/libei/-/archive/{version}/libei-{version}.tar.gz
depends: [libevdev]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dtests=disabled ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
