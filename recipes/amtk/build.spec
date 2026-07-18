---
name: amtk
version: 5.8.0
src: https://github.com/gedit-technology/libgedit-amtk/archive/refs/tags/{version}.tar.gz
depends: [gtk3]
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
