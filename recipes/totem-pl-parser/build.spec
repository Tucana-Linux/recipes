---
name: totem-pl-parser
version: 3.26.6
src: https://download.gnome.org/sources/totem-pl-parser/3.26/totem-pl-parser-{version}.tar.xz
depends: [uchardet, glib, libarchive, libgcrypt]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
