---
name: libdex
version: 1.1.0
src: https://download.gnome.org/sources/libdex/1.1/libdex-{version}.tar.xz
depends: [glib, liburing]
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
