---
name: gnome-browser-connector
version: 42.1
src: https://download.gnome.org/sources/gnome-browser-connector/{major}/gnome-browser-connector-{version}.tar.xz
depends: [unzip, gnome-shell, glib, pygobject3]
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
