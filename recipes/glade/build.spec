---
name: glade
version: 3.40.0
src: https://download.gnome.org/sources/glade/{version}/glade-{version}.0.tar.xz
depends: [libglade, gtk2, gtk$MAJOR, gtk4]
---
GNOME_MAJOR=4$MAJOR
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
