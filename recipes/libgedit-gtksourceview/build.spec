---
name: libgedit-gtksourceview
version: 299.4.0
src: https://download.gnome.org/sources/libgedit-gtksourceview/{major}/libgedit-gtksourceview-{version}.tar.xz
depends: [gtk3, libxml2]
---
# Get Package

# Build

mkdir build-gedit
cd build-gedit

meson setup --prefix=/usr       \
            --buildtype=release \
            -Dgtk_doc=false     \
            ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
