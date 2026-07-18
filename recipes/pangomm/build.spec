---
name: pangomm
version: 2.56.1
src: https://download.gnome.org/sources/pangomm/2.56/pangomm-{version}.tar.xz
depends: [libcairomm, glibmm, pango]
---
# This is the newer (4) version of pangomm see note in gtkmm4

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
