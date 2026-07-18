---
name: libhandy
version: 1.8.3
src: https://download.gnome.org/sources/libhandy/1.8/libhandy-{version}.tar.xz
depends: [vala, gtk3]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release ..

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
