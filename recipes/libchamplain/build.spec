---
name: libchamplain
version: 0.12.21
src: https://download.gnome.org/sources/libchamplain/0.12/libchamplain-{version}.tar.xz
depends: [clutter-gtk, gtk3, libsoup3, sqlite, gobject-introspection]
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
