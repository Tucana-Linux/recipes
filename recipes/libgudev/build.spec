---
name: libgudev
version: 238
src: https://download.gnome.org/sources/libgudev/{version}/libgudev-{version}.tar.xz
depends: [glib]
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
