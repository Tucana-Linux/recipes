---
name: blueprint-compiler
version: 0.20.4
src: https://download.gnome.org/sources/blueprint-compiler/0.20/blueprint-compiler-{version}.tar.xz
depends: [gobject-introspection, pygobject3]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
