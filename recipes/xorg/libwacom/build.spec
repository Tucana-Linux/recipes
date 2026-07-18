---
name: libwacom
version: 2.18.0
src: https://github.com/linuxwacom/libwacom/releases/download/libwacom-{version}/libwacom-{version}.tar.xz
depends: [librsvg, libevdev, libgudev, libxml2]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dtests=disabled ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
