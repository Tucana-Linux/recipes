---
name: gnome-weather
version: 49.0
src: https://download.gnome.org/sources/gnome-weather/{major}/gnome-weather-{version}.tar.xz
depends: [libgweather, libadwaita, gjs, libhandy]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
