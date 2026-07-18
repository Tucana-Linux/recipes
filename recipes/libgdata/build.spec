---
name: libgdata
version: 0.18.1
src: https://download.gnome.org/sources/libgdata/0.18/libgdata-{version}.tar.xz
depends: [gcr, gobject-introspection, libsoup, gnome-online-accounts, gtk3, json-glib, vala]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr                 \
      --buildtype=release           \
      -Dgtk_doc=true               \
      -Dalways_build_tests=false .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
