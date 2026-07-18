---
name: gst-plugins-ugly
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gst-plugins-ugly/gst-plugins-ugly-{version}.tar.xz
depends: [gst-plugins-base, a52dec, x264, libdvdread]
---
# Get Package

# Build

mkdir build
cd build

meson  --prefix=/usr       \
       --buildtype=release \
       -Dgpl=enabled  \
       -Dpackage-origin=https://github.com/xXTeraXx/Tucana \
       -Dpackage-name="GStreamer $PKG_VER for Tucana"    \
       --wrap-mode=nodownload

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
