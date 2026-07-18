---
name: graphene
version: 1.10.8
src: https://download.gnome.org/sources/graphene/1.10/graphene-{version}.tar.xz
depends: [glib]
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
