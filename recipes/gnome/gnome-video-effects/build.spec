---
name: gnome-video-effects
version: 0.6.0
src: https://download.gnome.org/sources/gnome-video-effects/0.6/gnome-video-effects-{version}.tar.xz
depends: [gst-plugins-good]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
