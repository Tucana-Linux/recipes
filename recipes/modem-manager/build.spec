---
name: modem-manager
version: 1.24.2
src: https://gitlab.freedesktop.org/mobile-broadband/ModemManager/-/archive/{version}/ModemManager-{version}.tar.gz
depends: [libgudev, glib, libmbim, libqmi, polkit, vala]
---
# Get Package

# Build

mkdir build
cd build

meson setup ..                 \
      --prefix=/usr            \
      --buildtype=release      \
      -Dbash_completion=false \
      -Dman=false             \
      -Dqrtr=false  

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
