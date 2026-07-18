---
name: gst-plugins-good
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gst-plugins-good/gst-plugins-good-{version}.tar.xz
depends: [gst-plugins-base, cairo, flac, gdk-pixbuf, lame, libsoup3, libvpx, mpg123, pulseaudio]
---
# Get Package

# Build

mkdir build
cd build

meson  --prefix=/usr       \
       --buildtype=release \
       -Dpackage-origin=https://github.com/xXTeraXx/Tucana \
       -Dpackage-name="GStreamer $PKG_VER for Tucana"    \
       --wrap-mode=nodownload

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
