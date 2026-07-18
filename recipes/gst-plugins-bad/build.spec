---
name: gst-plugins-bad
version: 1.28.2
src: https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-{version}.tar.xz
depends: [libsrtp, libnice, gst-plugins-base, libdvdread, libdvdnav, soundtouch]
---
# Get Package

# Build

mkdir build
cd build

meson  --prefix=/usr       \
       --buildtype=release \
       -Dpackage-origin=https://github.com/xXTeraXx/Tucana \
       -Dgst-plugins-bad:webrtc=enabled \
       -Dpackage-name="GStreamer $PKG_VER for Tucana"    \
       --wrap-mode=nodownload

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
