---
name: libshumate
version: 1.6.0
src: https://download.gnome.org/sources/libshumate/1.6/libshumate-{version}.tar.xz
depends: [protobuf-c, gtk4, libsoup3, sqlite]
make_depends: [protobuf-c, json-glib, librsvg]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build
dot -c
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release --wrap-mode=nodownload ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
