---
name: gnome-shell-extensions
version: 50.0
src: https://download.gnome.org/sources/gnome-shell-extensions/{major}/gnome-shell-extensions-{version}.tar.xz
depends: [libgtop, sassc]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr .. 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
