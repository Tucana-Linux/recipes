---
name: libcloudproviders
version: 0.4.0
src: https://download.gnome.org/sources/libcloudproviders/0.4/libcloudproviders-{version}.tar.xz
depends: [glib]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
