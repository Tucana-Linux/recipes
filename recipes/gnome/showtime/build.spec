---
name: showtime
version: 50.0
src: https://download.gnome.org/sources/showtime/{major}/showtime-{version}.tar.xz
depends: [graphene, gst-plugins-rs, gst-plugins-bad, gtk4, libadwaita]
make_depends: [blueprint-compiler]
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
