---
name: libmbim
version: 1.34.0
src: https://gitlab.freedesktop.org/mobile-broadband/libmbim/-/archive/{version}/libmbim-{version}.tar.gz
depends: [glib]
---
# Get Package

# Build

mkdir build
cd build

meson setup ..                 \
      --prefix=/usr            \
      --buildtype=release      \
      -Dbash_completion=false \
      -Dman=false  

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
