---
name: gnome-tweaks
version: 49.0
src: https://download.gnome.org/sources/gnome-tweaks/{major}/gnome-tweaks-{version}.tar.xz
depends: [libadwaita, gtk4, gsettings-desktop-schemas, libhandy, pygobject3]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
