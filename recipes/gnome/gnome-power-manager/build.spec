---
name: gnome-power-manager
version: 50.0
src: https://download.gnome.org/sources/gnome-power-manager/{major}/gnome-power-manager-{version}.tar.xz
depends: [gtk3, upower]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr  --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
