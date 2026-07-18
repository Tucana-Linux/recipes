---
name: gst-plugins-base
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gst-plugins-base/gst-plugins-base-{version}.tar.xz
depends: [gstreamer, alsa-lib, gobject-introspection, iso-codes, libgudev, libjpeg-turbo, libogg, libpng, libtheora, libvorbis, mesa, pango, wayland-protocols, xorg-libs, gtk3]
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
