---
name: dynamic-wallpaper
version: 0.1.0
src: https://github.com/dusansimic/dynamic-wallpaper/archive/refs/tags/{version}.tar.gz
depends: [gtk4, libadwaita]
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
