---
name: libevdev
version: 1.13.6
src: https://www.freedesktop.org/software/libevdev/libevdev-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr    \
      --buildtype=release      \
      -Ddocumentation=disabled

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
