---
name: libwnck
version: 43.3
src: https://download.gnome.org/sources/libwnck/{major}/libwnck-{version}.tar.xz
depends: [gtk3, gobject-introspection, startup-notification]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
