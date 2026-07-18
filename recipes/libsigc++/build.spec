---
name: libsigc++
version: 3.6.0
src: https://download.gnome.org/sources/libsigc++/3.6/libsigc++-{version}.tar.xz
make_depends: [boost]
---
#HOLD_TUCANA
# this the newer version for gtkmm4

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
