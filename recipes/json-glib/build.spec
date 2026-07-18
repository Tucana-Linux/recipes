---
name: json-glib
version: 1.10.8
src: https://download.gnome.org/sources/json-glib/1.10/json-glib-{version}.tar.xz
depends: [glib]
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
