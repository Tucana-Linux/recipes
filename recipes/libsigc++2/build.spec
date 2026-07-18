---
name: libsigc++2
version: 2.12.1
src: https://download.gnome.org/sources/libsigc++/2.12/libsigc++-{version}.tar.xz
---
#HOLD_TUCANA
# this the older version for gtkmm3

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
