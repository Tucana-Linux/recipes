---
name: dconf-editor
version: 49.0
src: https://download.gnome.org/sources/dconf-editor/{major}/dconf-editor-{version}.tar.xz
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
