---
name: colord-gtk
version: 0.3.1
src: https://www.freedesktop.org/software/colord/releases/colord-gtk-{version}.tar.xz
depends: [colord, gtk3, gtk4, gobject-introspection, vala]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr       \
            --buildtype=release \
            -Dgtk4=true         \
            -Dvapi=true         \
            -Ddocs=false        \
            -Dman=false         \
            ..           

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
