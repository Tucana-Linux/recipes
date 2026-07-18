---
name: gtkmm3
version: 3.24.9
src: https://download.gnome.org/sources/gtkmm/3.24/gtkmm-{version}.tar.xz
depends: [atkmm3, gtk3, pangomm3]
---
# Get Package

# Build

mkdir build1
cd build1

meson setup --prefix=/usr --buildtype=release .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
