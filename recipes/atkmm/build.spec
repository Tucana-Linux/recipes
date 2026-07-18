---
name: atkmm
version: 2.36.3
src: https://download.gnome.org/sources/atkmm/2.36/atkmm-{version}.tar.xz
depends: [at-spi2-core, glibmm]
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
