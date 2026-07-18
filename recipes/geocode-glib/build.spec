---
name: geocode-glib
version: 3.26.4
src: https://download.gnome.org/sources/geocode-glib/3.26/geocode-glib-{version}.tar.xz
depends: [glib, json-glib, libsoup]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix /usr --buildtype=release -Denable-gtk-doc=false -Dsoup2=false .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
