---
name: gexiv2
version: 0.14.6
src: https://download.gnome.org/sources/gexiv2/0.14/gexiv2-{version}.tar.xz
depends: [exiv2, vala]
---
#HOLD_TUCANA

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
