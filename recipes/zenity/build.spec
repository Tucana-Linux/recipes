---
name: zenity
version: 4.2.2
src: https://download.gnome.org/sources/zenity/4.2/zenity-{version}.tar.xz
depends: [webkitgtk5.0, libadwaita, itstool, libnotify]
---
GNOME_MAJOR=43
GNOME_MINOR=0
#ARCH_PKG=zenity
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release -Dmanpage=false -Dwebkitgtk=true ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
