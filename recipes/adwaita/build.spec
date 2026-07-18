---
name: adwaita
version: 50.0
src: https://download.gnome.org/sources/adwaita-icon-theme/{major}/adwaita-icon-theme-{version}.tar.xz
make_depends: [meson, ninja, glib]
---
GNOME_MAJOR=$(echo $PKG_VER | sed 's/\..*//g')
GNOME_MINOR=$(echo $PKG_VER | sed 's/.*\.//g')

# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
DESTDIR=$PKG_DIR ninja install

sudo
