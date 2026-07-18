---
name: xf86-input-wacom
version: 1.2.3
src: https://github.com/linuxwacom/xf86-input-wacom/releases/download/xf86-input-wacom-{version}/xf86-input-wacom-{version}.tar.bz2
depends: [libwacom, xorg-server]
make_depends: [xorg]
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
