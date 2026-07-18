---
name: gst-libav
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gst-libav/gst-libav-{version}.tar.xz
depends: [ffmpeg, gst-plugins-base]
make_depends: [yasm]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson  setup --prefix=/usr       \
       --buildtype=release \
       -Dpackage-name="GStreamer $PKG_VER For Tucana" &&

ninja

# Install
DESTDIR=$PKG_DIR ninja install
ninja install
