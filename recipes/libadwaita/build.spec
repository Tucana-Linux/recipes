---
name: libadwaita
version: 1.9.0
src: https://download.gnome.org/sources/libadwaita/1.9/libadwaita-{version}.tar.xz
depends: [gtk4, vala, appstream]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
