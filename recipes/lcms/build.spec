---
name: lcms
version: 2.16
src: https://github.com/mm2/Little-CMS/releases/download/lcms{version}/lcms2-{version}.tar.gz
depends: [libjpeg-turbo, libtiff]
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
