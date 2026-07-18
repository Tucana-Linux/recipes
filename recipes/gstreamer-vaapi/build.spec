---
name: gstreamer-vaapi
version: 1.26.10
src: https://gstreamer.freedesktop.org/src/gstreamer-vaapi/gstreamer-vaapi-{version}.tar.xz
depends: [libva, wayland, libglvnd, gstreamer, alsa-lib, gobject-introspection, iso-codes, libgudev, libjpeg-turbo, libogg, libpng, libtheora, libvorbis, mesa, pango, wayland-protocols, xorg-libs, gtk3]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr       \
       --buildtype=release \
       -Dpackage-origin=https://github.com/xXTeraXx/Tucana \
       --wrap-mode=nodownload

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
