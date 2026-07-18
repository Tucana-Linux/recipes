---
name: libqmi
version: 1.38.0
src: https://gitlab.freedesktop.org/mobile-broadband/libqmi/-/archive/{version}/libqmi-{version}.tar.gz
depends: [glib, libgudev, libmbim]
---
# Get Package

# Build

mkdir build
cd build

meson setup ..                 \
      --prefix=/usr            \
      --buildtype=release      \
      -Dbash_completion=false \
      -Dqrtr=false            \
      -Dman=false  

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
