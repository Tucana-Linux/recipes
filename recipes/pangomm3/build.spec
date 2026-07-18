---
name: pangomm3
version: 2.46.4
src: https://download.gnome.org/sources/pangomm/2.46/pangomm-{version}.tar.xz
depends: [libcairomm3, glibmm3, pango]
---
# This is the older (3) version of pangomm see note in gtkmm4
#HOLD_TUCANA

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
