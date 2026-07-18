---
name: rest
version: 0.9.1
src: https://download.gnome.org/sources/rest/0.9/rest-{version}.tar.xz
depends: [glib, json-glib, libxml2, libsoup3]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release -Dgtk_doc=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
