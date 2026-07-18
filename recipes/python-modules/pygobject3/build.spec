---
name: pygobject3
version: 3.56.2
src: https://download.gnome.org/sources/pygobject/3.56/pygobject-{version}.tar.gz
depends: [python, gobject-introspection, cairo]
make_depends: [git]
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
