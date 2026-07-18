---
name: gnome-autoar
version: 0.4.5
src: https://download.gnome.org/sources/gnome-autoar/0.4/gnome-autoar-{version}.tar.xz
depends: [libarchive, gtk3]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dvapi=true -Dtests=true 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
