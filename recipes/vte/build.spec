---
name: vte
version: 0.82.3
src: https://download.gnome.org/sources/vte/0.82/vte-{version}.tar.xz
depends: [icu, gtk3, libxml2, pcre2, gnutls, gobject-introspection, vala]
---
# Get Package

# Build
# For some reason it needs /usr/local/include to be a directory?
mkdir -p /usr/local/include
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dfribidi=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
