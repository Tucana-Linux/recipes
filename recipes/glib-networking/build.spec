---
name: glib-networking
version: 2.80.1
src: https://download.gnome.org/sources/glib-networking/2.80/glib-networking-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build

meson setup \
   --prefix=/usr       \
   --buildtype=release \
   -Dlibproxy=disabled \
   ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
