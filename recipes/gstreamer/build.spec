---
name: gstreamer
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gstreamer/gstreamer-{version}.tar.xz
depends: [libunwind, glib, gobject-introspection]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson  setup --prefix=/usr       \
       --buildtype=release \
       -Dgst_debug=true \
       -Dpackage-name="GStreamer $PKG_VER For Tucana" &&

ninja

# Install
DESTDIR=$PKG_DIR ninja install
ninja install
