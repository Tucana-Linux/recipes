---
name: libgnomekbd
version: 3.28.1
src: https://download.gnome.org/sources/libgnomekbd/3.28/libgnomekbd-{version}.tar.xz
depends: [dconf, gtk3, libxklavier]
---
GNOME_MAJOR=43
GNOME_MINOR=0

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
