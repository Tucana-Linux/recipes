---
name: grilo
version: 0.3.19
src: https://download.gnome.org/sources/grilo/0.3/grilo-{version}.tar.xz
depends: [glib, gobject-introspection, gtk3, libsoup3, totem-pl-parser, vala]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr       \
      --buildtype=release \
      -Denable-gtk-doc=true ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
