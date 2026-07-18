---
name: libproxy
version: 0.5.12
src: https://github.com/libproxy/libproxy/archive/refs/tags/{version}.tar.gz
depends: [curl, duktape, glib]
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
