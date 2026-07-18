---
name: tinysparql
version: 3.11.0
src: https://download.gnome.org/sources/tinysparql/3.11/tinysparql-{version}.tar.xz
depends: [json-glib, libseccomp, vala, gobject-introspection, icu, libsoup3, gtk-doc]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr       \
      --buildtype=release \
      -Ddocs=false        \
      -Dman=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
