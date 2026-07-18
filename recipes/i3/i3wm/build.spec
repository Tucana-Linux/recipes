---
name: i3wm
version: 4.25.1
src: https://i3wm.org/downloads/i3-{version}.tar.xz
depends: [xcb-util-cursor, startup-notification, libev, yajl, xcb-xrm, xorg]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
