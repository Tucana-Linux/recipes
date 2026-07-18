---
name: xfce4-appfinder
version: 4.21.1
src: https://archive.xfce.org/src/xfce/xfce4-appfinder/4.21/xfce4-appfinder-{version}.tar.xz
depends: [garcon]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..
ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
