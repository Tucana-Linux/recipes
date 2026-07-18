---
name: gnome-console
version: 49.2
src: https://download.gnome.org/sources/gnome-console/{major}/gnome-console-{version}.tar.xz
depends: [libadwaita, libgtop]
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
