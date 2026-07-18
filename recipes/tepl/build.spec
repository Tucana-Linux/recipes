---
name: tepl
version: 6.12.0
src: https://download.gnome.org/sources/libgedit-tepl/6.12/libgedit-tepl-{version}.tar.xz
depends: [libhandy, libgedit-gfls, amtk, libgedit-gtksourceview, uchardet]
---
# Get Package

# Build

mkdir tbuild
cd tbuild

meson setup --prefix=/usr       \
            --buildtype=release \
            -Dgtk_doc=false     \
            ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
