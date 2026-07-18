---
name: babl
version: 0.1.126
src: https://download.gimp.org/pub/babl/0.1/babl-{version}.tar.xz
depends: [glib, librsvg]
---
# Get Package

# Build

mkdir bld
cd bld

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
