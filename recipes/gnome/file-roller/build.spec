---
name: file-roller
version: 44.6
src: https://download.gnome.org/sources/file-roller/{major}/file-roller-{version}.tar.xz
depends: [libportal, gtk3, cpio, itstool, desktop-file-utils, json-glib, libarchive, libnotify, libhandy]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dpackagekit=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo 
sudo
