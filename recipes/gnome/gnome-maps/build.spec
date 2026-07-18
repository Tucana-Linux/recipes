---
name: gnome-maps
version: 49.4
src: https://download.gnome.org/sources/gnome-maps/{major}/gnome-maps-{version}.tar.xz
depends: [protobuf-c, desktop-file-utils, folks, geoclue, geocode-glib, gjs, libchamplain, libgweather, libgee, libhandy, rest, libshumate, geocode-glib-2]
make_depends: [gnome]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
