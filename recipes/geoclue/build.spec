---
name: geoclue
version: 2.8.0
src: https://gitlab.freedesktop.org/geoclue/geoclue/-/archive/{version}/geoclue-{version}.tar.bz2
depends: [json-glib, libsoup3, modem-manager, avahi]
make_depends: [gtk-doc]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release -Dgtk-doc=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
