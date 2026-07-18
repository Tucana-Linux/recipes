---
name: xorgproto
version: 2025.1
src: https://xorg.freedesktop.org/archive/individual/proto/xorgproto-{version}.tar.xz
depends: [util-macros]
---
# Get Package

# Build

mkdir build
cd build
meson --prefix=/usr -Dlegacy=true .. 

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
