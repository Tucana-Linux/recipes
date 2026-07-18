---
name: libxkbcommon
version: 1.13.1
src: https://github.com/xkbcommon/libxkbcommon/archive/refs/tags/xkbcommon-{version}.tar.gz
depends: [xkeyboard-config, libxcb, wayland, wayland-protocols]
---
# Get Package

# Build

mkdir build
cd build

meson setup ..            \
      --prefix=/usr       \
      --buildtype=release \
      -Denable-docs=false

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
