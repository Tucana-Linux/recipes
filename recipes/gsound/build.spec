---
name: gsound
version: 1.0.3
src: https://download.gnome.org/sources/gsound/1.0/gsound-{version}.tar.xz
depends: [gobject-introspection, vala]
---
GNOME_MAJOR=43
GNOME_MINOR=0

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
