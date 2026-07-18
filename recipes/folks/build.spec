---
name: folks
version: 0.15.12
src: https://download.gnome.org/sources/folks/0.15/folks-{version}.tar.xz
depends: [evolution-data-server, gobject-introspection, libgee, dbusmock, telepathy-glib]
---
# Get Package

# Build

mkdir build &&
cd    build &&

CC="gcc -std=gnu89" meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
