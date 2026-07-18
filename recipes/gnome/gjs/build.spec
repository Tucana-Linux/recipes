---
name: gjs
version: 1.88.0
src: https://download.gnome.org/sources/gjs/1.88/gjs-{version}.tar.xz
depends: [cairo, dbus, gobject-introspection, js140]
---
# Get Package

# Build

mkdir gjs-build &&
cd    gjs-build &&

meson setup --prefix=/usr --buildtype=release --wrap-mode=nofallback .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
