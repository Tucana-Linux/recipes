---
name: picom
version: 12.4
src: https://github.com/yshui/picom/archive/refs/tags/v{version}.tar.gz
depends: [libev, xorg, libconfig, uthash]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
