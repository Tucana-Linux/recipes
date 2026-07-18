---
name: gnome-logs
version: 50.0
src: https://download.gnome.org/sources/gnome-logs/{major}/gnome-logs-{version}.tar.xz
depends: [gtk3, gsettings-desktop-schemas, itstool, desktop-file-utils]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
