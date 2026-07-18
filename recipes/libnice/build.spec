---
name: libnice
version: 0.1.23
src: https://gitlab.freedesktop.org/libnice/libnice/-/archive/{version}/libnice-{version}.tar.gz
depends: [glib, gnutls, gupnp-igd]
make_depends: [gstreamer]
---
#TAG_OVERRIDE

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
