---
name: libepoxy
version: 1.5.10
src: https://download.gnome.org/sources/libepoxy/1.5/libepoxy-{version}.tar.xz
depends: [mesa]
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
