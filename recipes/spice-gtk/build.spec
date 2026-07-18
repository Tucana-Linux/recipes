---
name: spice-gtk
version: 0.42
src: https://www.spice-space.org/download/gtk/spice-gtk-{version}.tar.xz
depends: [spice-protocol, gtk4, python-six, pyparsing]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
