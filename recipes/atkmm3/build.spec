---
name: atkmm3
version: 2.28.4
src: https://download.gnome.org/sources/atkmm/2.28/atkmm-{version}.tar.xz
depends: [at-spi2-core, glibmm3]
---
#HOLD_TUCANA
#stuck on gtk3

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
