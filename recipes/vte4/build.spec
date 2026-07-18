---
name: vte4
version: 0.82.3
src: https://download.gnome.org/sources/vte/0.82/vte-{version}.tar.xz
depends: [icu, gtk3, libxml2, pcre2, gnutls, gobject-introspection, vala]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dfribidi=false .. -Dgtk4=true

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
