---
name: clutter
version: 1.26.4
src: https://download.gnome.org/sources/clutter/1.26/clutter-{version}.tar.xz
depends: [cogl, at-spi2-core, cogl, json-glib, gtk3, libgudev, libxkbcommon, wayland]
---
# Get Package

# Build

./configure --prefix=/usr               \
            --sysconfdir=/etc           \
            --enable-egl-backend        \
            --enable-evdev-input        \
            --enable-wayland-backend    \
            --enable-wayland-compositor

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
